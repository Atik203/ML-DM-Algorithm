"""Reproduce the 30 grocery transactions used by the Apriori notebook (#08)."""
import csv
from pathlib import Path

transactions = [
    ["milk", "bread", "butter", "eggs"],
    ["milk", "bread", "butter"],
    ["coffee", "sugar", "bread"],
    ["milk", "bread", "eggs", "cheese"],
    ["tea", "sugar", "bread", "jam"],
    ["milk", "bread", "butter", "jam"],
    ["coffee", "sugar", "milk"],
    ["milk", "bread", "butter", "eggs"],
    ["tea", "sugar", "jam"],
    ["milk", "bread", "cheese"],
    ["coffee", "sugar", "bread", "butter"],
    ["milk", "bread", "butter", "eggs"],
    ["eggs", "bread", "cheese"],
    ["milk", "bread", "butter", "jam"],
    ["coffee", "sugar", "milk", "bread"],
    ["tea", "sugar", "bread", "butter"],
    ["milk", "bread", "eggs", "butter"],
    ["coffee", "sugar", "tea", "jam"],
    ["milk", "bread", "cheese", "butter"],
    ["milk", "bread", "butter", "eggs"],
    ["coffee", "sugar", "bread", "eggs"],
    ["tea", "sugar", "milk", "bread"],
    ["milk", "bread", "butter", "jam"],
    ["eggs", "cheese", "bread"],
    ["coffee", "sugar", "milk", "bread"],
    ["milk", "bread", "butter", "eggs"],
    ["tea", "sugar", "jam", "bread"],
    ["milk", "bread", "cheese", "eggs"],
    ["coffee", "sugar", "butter", "bread"],
    ["milk", "bread", "butter", "eggs", "jam"],
]

p = Path(__file__).resolve().parent.parent / "data" / "Data-Mining" / "market_basket.csv"
with p.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["TransactionID"] + [f"Item{i}" for i in range(1, 6)])
    for tid, items in enumerate(transactions, start=1):
        w.writerow([f"T{tid:03d}"] + items + [""] * (5 - len(items)))
print("wrote", p, "rows:", len(transactions))
