"""
Export executed Jupyter notebooks (with outputs) to print-ready A4 PDFs.

Pipeline per notebook:
    .ipynb --(nbconvert)--> HTML --(Chrome CDP Page.printToPDF)--> PDF

Two categories (Machine-Learning, Data-Mining) each get:
    pdf/<category>/<notebook>.pdf           one A4 PDF per notebook
    pdf/<category>/00_combined_all_notebooks.pdf   one combined PDF for that category

Usage:
    python scripts/export_pdf.py                       # all notebooks + both combined PDFs
    python scripts/export_pdf.py Data-Mining 01_error_detection_and_fixing.ipynb
"""
import argparse
import base64
import json
import pathlib
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request

import websocket
from nbconvert import HTMLExporter

ROOT = pathlib.Path(__file__).resolve().parent.parent
NB_DIR = ROOT / "notebooks"
OUT_DIR = ROOT / "pdf"
CATEGORIES = ["Machine-Learning", "Data-Mining"]
PORT = 9223
BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

PRINT_CSS = """
<style>
  @page { size: A4 portrait; margin: 5mm; }
  html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  body { font-size: 12px !important; }
  pre, code, .highlight { white-space: pre-wrap !important; word-break: break-word !important; }
  .jp-InputArea-editor pre, .input_area pre { font-size: 11px !important; line-height: 1.1 !important; }
  .jp-OutputArea-output pre, .output_subarea pre { font-size: 10.5px !important; line-height: 1.1 !important; }
  .jp-RenderedImage, .output_png, img { page-break-inside: avoid; max-width: 100% !important; }
  .jp-InputPrompt, .jp-OutputPrompt, .prompt { display: none !important; }
  .jp-Cell, .cell { margin: 3px 0 !important; padding: 0 !important; }
  h1, h2, h3 { break-after: avoid-page; page-break-after: avoid; }
  section.notebook + section.notebook { border-top: 1.5px solid #999; margin-top: 10px; padding-top: 8px; }
</style>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
"""

# Compact, larger-print stylesheet for the Data-Mining assignment PDFs
# (readable 12px body / 11px code & output, airy spacing, capped plot heights for printing/submission)
DM_PRINT_CSS = """
<style>
  @page { size: A4 portrait; margin: 5mm 5.5mm; }
  html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  body { font-size: 12px !important; line-height: 1.2 !important; }
  h1 { font-size: 16px !important; margin: 5px 0 4px !important; }
  h2 { font-size: 14px !important; margin: 6px 0 3px !important; }
  h3 { font-size: 12.5px !important; margin: 4px 0 3px !important; }
  h1, h2, h3 { break-after: avoid-page; page-break-after: avoid; }
  .jp-RenderedHTMLCommon p, .jp-RenderedHTMLCommon li { margin: 3px 0 !important; line-height: 1.22 !important; }
  .jp-RenderedHTMLCommon table { font-size: 11px !important; }
  .jp-Cell, .cell { margin: 2px 0 !important; padding: 0 !important; }
  .jp-Cell + .jp-Cell { margin-top: 4px !important; }
  .jp-Cell-inputWrapper, .jp-Cell-outputWrapper, .jp-InputArea, .jp-OutputArea { margin: 0 !important; padding: 0 !important; }
  .jp-InputArea-editor { border: 1px solid #ddd !important; margin: 3px 0 !important; }
  pre, code, .highlight { white-space: pre-wrap !important; word-break: break-word !important; }
  .jp-InputArea-editor pre, .input_area pre { font-size: 11px !important; line-height: 1.06 !important; padding: 3px 5px !important; }
  .jp-OutputArea-output pre, .output_subarea pre { font-size: 11px !important; line-height: 1.05 !important; margin: 0 !important; padding: 2px 4px !important; }
  .jp-OutputArea-output, .output_subarea { margin: 0 !important; padding: 0 !important; overflow: visible !important; }
  .jp-RenderedImage, .output_png, img {
    page-break-inside: avoid; max-width: 100% !important; max-height: 54mm !important;
    width: auto !important; height: auto !important; margin: 3px auto !important; display: block;
  }
  .jp-InputPrompt, .jp-OutputPrompt, .prompt { display: none !important; }
  hr { border: none !important; border-top: 1px solid #999 !important; margin: 8px 0 6px !important; }
  section.notebook + section.notebook { border-top: 1px solid #999; margin-top: 6px; padding-top: 4px; }
</style>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
"""


def export_html(ipynb: pathlib.Path, css: str = PRINT_CSS) -> str:
    exporter = HTMLExporter()
    exporter.template_name = "lab"
    body, _ = exporter.from_filename(str(ipynb))
    return body.replace("</head>", css + "</head>", 1)


def build_combined_html(html_docs: list[tuple[str, str]]) -> str:
    """Join notebook HTML bodies into one document, each notebook flowing continuously."""
    first_name, first_html = html_docs[0]
    sections = []
    for name, html in html_docs:
        body = re.search(r"<body[^>]*>(.*)</body>", html, flags=re.S | re.I)
        inner = body.group(1) if body else html
        sections.append(f'<section class="notebook" data-notebook="{name}">{inner}</section>')
    return re.sub(
        r"<body[^>]*>.*</body>",
        lambda _m: "<body>" + "\n".join(sections) + "</body>",
        first_html,
        flags=re.S | re.I,
    )


def cdp_print(html_path: pathlib.Path, pdf_path: pathlib.Path) -> None:
    """Print a local HTML file to PDF through Chrome DevTools Protocol."""
    browser = next((p for p in BROWSERS if pathlib.Path(p).exists()), None)
    if browser is None:
        sys.exit("No Chrome/Edge browser found for PDF export.")
    profile = pathlib.Path.home() / "chromeprof_cdp_assign"
    proc = subprocess.Popen(
        [browser, "--headless=new", "--disable-gpu", "--no-sandbox",
         f"--remote-debugging-port={PORT}", f"--user-data-dir={profile}", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(60):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json/version", timeout=2).read()
                break
            except Exception:
                time.sleep(0.5)
        url = html_path.resolve().as_uri()
        req = urllib.request.Request(
            f"http://127.0.0.1:{PORT}/json/new?" + urllib.parse.quote(url, safe=":/%#"),
            method="PUT",
        )
        tgt = json.loads(urllib.request.urlopen(req, timeout=10).read())
        ws = websocket.create_connection(tgt["webSocketDebuggerUrl"], timeout=300)
        msg_id = [0]

        def send(method, params=None):
            msg_id[0] += 1
            ws.send(json.dumps({"id": msg_id[0], "method": method, "params": params or {}}))
            while True:
                msg = json.loads(ws.recv())
                if msg.get("id") == msg_id[0]:
                    return msg

        send("Page.enable")
        send("Emulation.setEmulatedMedia", {"media": "print"})
        # Wait for MathJax to finish typesetting LaTeX in markdown cells
        last, stable = -1, 0
        for _ in range(60):
            r = send("Runtime.evaluate", {
                "expression": "document.readyState + '|' + document.querySelectorAll('mjx-container').length",
                "returnByValue": True,
            })
            val = (r.get("result", {}).get("result", {}) or {}).get("value", "")
            if isinstance(val, str) and val.startswith("complete"):
                n = int(val.split("|")[1])
                if n == last:
                    stable += 1
                    if stable >= 2:
                        break
                else:
                    stable = 0
                last = n
            time.sleep(0.6)
        res = send("Page.printToPDF", {"printBackground": True, "preferCSSPageSize": True})
        pdf_path.write_bytes(base64.b64decode(res["result"]["data"]))
        ws.close()
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


def main() -> None:
    parser = argparse.ArgumentParser(description="Export categorized notebooks to A4 PDFs.")
    parser.add_argument("args", nargs="*", help="optional: <category> [notebook ...]")
    args = parser.parse_args()
    if args.args and args.args[0] in CATEGORIES:
        cats = [args.args[0]]
        filters = set(args.args[1:])
    elif args.args:
        cats = CATEGORIES
        filters = set(args.args)
    else:
        cats, filters = CATEGORIES, set()

    for cat in cats:
        css = DM_PRINT_CSS if cat == "Data-Mining" else PRINT_CSS
        in_dir, out_dir = NB_DIR / cat, OUT_DIR / cat
        out_dir.mkdir(parents=True, exist_ok=True)
        # A single combined notebook (00_all_12_assignments.ipynb) is the source of the
        # combined PDF when present; it is not printed as an individual notebook.
        combined_src = sorted(in_dir.glob("00_all_*.ipynb"))[0] if list(in_dir.glob("00_all_*.ipynb")) else None
        paths = sorted(p for p in in_dir.glob("*.ipynb")
                       if not p.name.startswith("00_") and (not filters or p.name in filters))
        html_docs = []
        for ipynb in paths:
            html_path = out_dir / (ipynb.stem + ".html")
            pdf_path = out_dir / (ipynb.stem + ".pdf")
            html = export_html(ipynb, css)
            html_path.write_text(html, encoding="utf-8")
            print(f"[{cat}] {pdf_path.name}")
            cdp_print(html_path, pdf_path)
            html_docs.append((ipynb.stem, html))
        # Combined PDF for this category (all notebooks when running with no name filter)
        if not filters and (combined_src or html_docs):
            combined_html = out_dir / "00_combined_all_notebooks.html"
            combined_pdf = out_dir / "00_combined_all_notebooks.pdf"
            if combined_src:
                combined_html.write_text(export_html(combined_src, css), encoding="utf-8")
                print(f"[{cat}] {combined_pdf.name} (from {combined_src.name})")
            else:
                combined_html.write_text(build_combined_html(html_docs), encoding="utf-8")
                print(f"[{cat}] {combined_pdf.name} (combined, {len(html_docs)} notebooks)")
            cdp_print(combined_html, combined_pdf)


if __name__ == "__main__":
    main()
