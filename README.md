# ML-DM-Algorithm

Repository: <https://github.com/Atik203/ML-DM-Algorithm>

Pre-executed Jupyter notebooks for **Machine Learning** (11 experiments from the original
ML Algorithms laboratory manual) and **Data Mining** (12 programs from the CSE 4891 Data
Mining assignment), organized into parallel `Machine-Learning` and `Data-Mining` folders.
Every notebook follows the same format: numbered notebooks, markdown step-by-step algorithm
guides, `# ---- ... ----` commented code sections, real CSV datasets, printed outputs and
embedded plots.

---

## Repository structure

```
├── data/
│   ├── Machine-Learning/              # 8 CSVs used by the 11 ML notebooks
│   │   ├── mall_customers.csv         # Mall Customers Segmentation
│   │   ├── airline_passengers.csv     # Monthly Airline Passengers Time Series
│   │   ├── heart_disease.csv          # Heart Disease (numerical & categorical)
│   │   ├── earthquakes.csv            # USGS global earthquake catalogue (2023)
│   │   ├── stock_index.csv            # DAX stock index daily prices 1991-1998
│   │   ├── geyser.csv                 # Old Faithful geyser eruption data
│   │   ├── motorcycle.csv             # Motorcycle impact accelerometer data (MASS mcycle)
│   │   └── sms_spam.csv               # SMS Spam Collection (5,572 labelled messages)
│   └── Data-Mining/                   # 11 CSVs used by the 12 DM notebooks
│       ├── mall_customers.csv
│       ├── mall_customers_dirty.csv   # #01: documented injected data-entry errors
│       ├── mall_customers_noisy.csv   # #02: injected noise + 12 labelled outliers
│       ├── heart_disease.csv
│       ├── geyser.csv
│       ├── motorcycle.csv
│       ├── market_basket.csv          # #08: 30 grocery transactions
│       ├── sms_spam.csv
│       ├── earthquakes.csv
│       ├── airline_passengers.csv
│       └── stock_index.csv
├── notebooks/
│   ├── Machine-Learning/              # 11 executed ML notebooks
│   │   ├── 01_clustering_algorithms.ipynb            # K-Means, Modified K-Means, Ward, FCM
│   │   ├── 02_density_based_learning.ipynb           # DBSCAN, HDBSCAN
│   │   ├── 03_semi_supervised_learning.ipynb         # Self-Training Classifier
│   │   ├── 04_ensemble_learning.ipynb                # RFR, RFC, XGBoost, AdaBoost, CatBoost
│   │   ├── 05_multilayer_perceptron.ipynb            # MLPClassifier & PyTorch Deep MLP
│   │   ├── 06_recurrent_neural_network.ipynb         # Vanilla RNN vs LSTM
│   │   ├── 07_self_organizing_map.ipynb              # Kohonen SOM + U-Matrix
│   │   ├── 08_hidden_markov_model.ipynb              # Gaussian HMM (Baum-Welch, Viterbi)
│   │   ├── 09_support_vector_machine.ipynb           # SVC & SVR
│   │   ├── 10_large_language_model.ipynb             # Tokenizer, sentiment, generation, fine-tuning
│   │   └── 11_generalized_regression_neural_network.ipynb  # GRNN (Specht 1991)
│   └── Data-Mining/                   # 12 executed DM assignment notebooks + 1 combined
│       ├── 00_all_12_assignments.ipynb   # all 12 problems in one notebook, imports once
│       ├── 01_error_detection_and_fixing.ipynb
│       ├── 02_noise_outlier_detection.ipynb
│       ├── 03_linear_regression.ipynb
│       ├── 04_multiple_linear_regression.ipynb
│       ├── 05_polynomial_nonlinear_regression.ipynb
│       ├── 06_logistic_regression.ipynb
│       ├── 07_decision_tree.ipynb
│       ├── 08_apriori_algorithm.ipynb
│       ├── 09_confusion_matrix_f1_precision_recall_roc.ipynb
│       ├── 10_k_nearest_neighbor_classifier.ipynb
│       ├── 11_k_means_clustering.ipynb
│       └── 12_bayes_classification.ipynb
├── scripts/
│   ├── export_pdf.py                  # Exports each category to A4 PDFs + one combined PDF
│   ├── make_dirty_datasets.py         # Reproduces DM #01/#02 derived CSVs from real data
│   └── make_market_basket.py          # Reproduces DM #08 market-basket CSV
├── pdf/
│   ├── Machine-Learning/              # 11 individual A4 PDFs + 00_combined_all_notebooks.pdf (43 pp)
│   └── Data-Mining/                   # 12 individual A4 PDFs + 00_combined_all_notebooks.pdf (46 pp)
├── .gitignore
└── README.md                          # This file
```

---

## 1. Machine-Learning notebooks (11 experiments)

| # | Notebook | Algorithms Covered | Primary Libraries | Dataset(s) |
| :---: | :--- | :--- | :--- | :--- |
| **01** | `01_clustering_algorithms.ipynb` | K-Means, Modified K-Means (outlier flag), Hierarchical (Ward), Fuzzy C-Means | `scikit-learn`, `scipy`, `numpy` | `mall_customers.csv` |
| **02** | `02_density_based_learning.ipynb` | DBSCAN, HDBSCAN (haversine metric) | `scikit-learn` | `earthquakes.csv` |
| **03** | `03_semi_supervised_learning.ipynb` | Self-Training Classifier (pseudo-labelling, RBF SVC base) | `scikit-learn` | Breast Cancer Wisconsin |
| **04** | `04_ensemble_learning.ipynb` | Random Forest Regressor/Classifier, XGBoost, AdaBoost, CatBoost | `scikit-learn`, `xgboost`, `catboost` | California Housing, Heart Disease |
| **05** | `05_multilayer_perceptron.ipynb` | `MLPClassifier`, custom PyTorch Deep MLP | `scikit-learn`, `torch` | Handwritten digits (8×8) |
| **06** | `06_recurrent_neural_network.ipynb` | Vanilla RNN (Elman), LSTM forecasting | `torch` | `airline_passengers.csv` + synthetic sequences |
| **07** | `07_self_organizing_map.ipynb` | Kohonen Self-Organizing Map, U-Matrix | `minisom` | UCI Wine Recognition |
| **08** | `08_hidden_markov_model.ipynb` | Gaussian HMM (Baum-Welch EM, Viterbi decoding) | `hmmlearn` | `stock_index.csv` |
| **09** | `09_support_vector_machine.ipynb` | Support Vector Classification (linear/poly/RBF), SVR | `scikit-learn` | Breast Cancer, `geyser.csv` |
| **10** | `10_large_language_model.ipynb` | Subword tokenization, sentiment inference, text generation, fine-tuning | `transformers`, `torch` | DistilBERT SST-2, DistilGPT2, `sms_spam.csv` |
| **11** | `11_generalized_regression_neural_network.ipynb` | Specht's GRNN from scratch, spread optimization | `numpy`, `scikit-learn` | `motorcycle.csv` |

---

## 2. Data-Mining assignment notebooks (12 programs)

Based on the 12 problems in `Assignment/assignment.jpg`; core algorithms implemented from
scratch and cross-checked against scikit-learn.

> **Combined notebook:** `00_all_12_assignments.ipynb` puts all 12 problems in one notebook:
> a single import/style cell at the top (libraries imported once), then numbered sections
> **1. Error Detection and Fixing** … **12. Bayes Classification** (number + title, no
> "Problem" prefix; heading font 19px) with the same cells, outputs and plots as the 12
> standalone notebooks. There is no cover/TOC page — the submission PDF starts directly
> with the import cell and section 1. It is the source of the combined Data-Mining PDF.

| # | Problem | Algorithms implemented | Primary libraries | Dataset(s) |
| :---: | :--- | :--- | :--- | :--- |
| **01** | Error detection and fixing | data profiling, duplicate detection, type coercion, domain-range validation, canonical label mapping, median/mode imputation | `numpy`, `pandas`, `matplotlib` | `mall_customers_dirty.csv` |
| **02** | Noise / outlier detection | Z-score, Tukey IQR fences, Isolation Forest, Local Outlier Factor, majority-vote consensus | `numpy`, `pandas`, `scikit-learn`, `matplotlib` | `mall_customers_noisy.csv` |
| **03** | Linear Regression | closed-form least squares (from scratch) + `LinearRegression`, RMSE/MAE/R², residuals | `numpy`, `pandas`, `scikit-learn`, `seaborn` | `geyser.csv` |
| **04** | Multiple linear Regression | normal equation `(XᵀX)β = Xᵀy` (from scratch), standardization, adjusted R² | `numpy`, `pandas`, `scikit-learn` | `heart_disease.csv` |
| **05** | Polynomial / non-linear Regression | polynomial basis expansion + normal equations, degree sweep, Ridge regularization | `numpy`, `pandas`, `scikit-learn` | `motorcycle.csv` |
| **06** | Logistic regression | sigmoid + binary cross-entropy, batch gradient descent (from scratch), ROC-AUC | `numpy`, `pandas`, `scikit-learn` | `heart_disease.csv` |
| **07** | Decision tree | recursive CART (Gini) from scratch, ID3 entropy/information gain, depth sweep | `numpy`, `pandas`, `scikit-learn` | `heart_disease.csv` |
| **08** | Apriori Algorithm | level-wise join + subset pruning, support/confidence/lift, binary-partition rules | `numpy`, `pandas`, `matplotlib`, `re` | `market_basket.csv`, `sms_spam.csv` |
| **09** | Confusion matrix, F1, Precision, Recall, ROC | TP/TN/FP/FN, all derived metrics, threshold-swept ROC + trapezoidal AUC | `numpy`, `pandas`, `scikit-learn` | `heart_disease.csv` |
| **10** | K-nearest neighbor classifier | Euclidean kNN, majority + distance-weighted voting, k sweep | `numpy`, `pandas`, `scikit-learn` | `heart_disease.csv` |
| **11** | K-mean clustering | Lloyd's K-Means with iteration trace, K-Means++, elbow + silhouette K selection | `numpy`, `pandas`, `scikit-learn`, `seaborn` | `mall_customers.csv` |
| **12** | Bayes Classification | Gaussian NB + Multinomial NB with Laplace smoothing (from scratch), zero-probability fix | `numpy`, `pandas`, `scikit-learn` | `heart_disease.csv`, `sms_spam.csv` |

### Data-Mining key results (pre-executed, seed 42)

| # | Result |
| :---: | :--- |
| 01 | 206 dirty rows → 200 clean rows; **0** remaining errors across all 5 error classes |
| 02 | 12 injected extreme outliers; Z-score / Isolation Forest / LOF each **F1 = 1.000**, IQR **F1 = 0.923** |
| 03 | `y = -1.939 + 0.0766 * waiting`, test **R² = 0.706**, RMSE = 0.517 |
| 04 | 8 predictors of `thalach`, test **R² = 0.390**, coefficients match scikit-learn exactly |
| 05 | Degree sweep 1–18 selects **d = 12** (test RMSE = 22.71 vs 46.34 for d = 1) |
| 06 | Gradient descent matches sklearn (100% prediction agreement), **Acc = 0.803**, **AUC = 0.866** |
| 07 | CART root split `cp <= 0.5` (same root for Gini and ID3 entropy) |
| 08 | 13 frequent itemsets and 12 strong grocery rules; real SMS rule `free -> call` (lift = 3.83) |
| 09 | Logistic Regression **F1 = 0.833**, **AUC = 0.869** — from-scratch equals sklearn to 4 dp |
| 10 | kNN agrees with sklearn for every `k = 1..15`; best **k = 12** (accuracy = 0.869) |
| 11 | Silhouette selects **K = 5**; Lloyd converges in 6 iterations, WCSS = 65.568, **ARI = 1.000** |
| 12 | Gaussian NB **F1 = 0.845**; Multinomial NB (Laplace α=1) **F1 = 0.941**; α=0 collapses to F1 = 0 |

---

## Environment setup and running locally

### 1. Environment & dependencies
The ML notebooks were produced on Python 3.12 (`.venv` with `torch`, `transformers`,
`xgboost`, `catboost`, `minisom`, `hmmlearn`, `scikit-learn`, `scipy`, `numpy`, `pandas`,
`matplotlib`, `seaborn`). The Data-Mining notebooks were executed and verified on Python
3.14 with `numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `scikit-learn`, `nbformat`,
`nbconvert`, `ipykernel` and `websocket-client`.

```powershell
pip install numpy pandas matplotlib seaborn scipy scikit-learn nbformat nbconvert ipykernel websocket-client
```

### 2. Kernel registration (one-time setup)
```powershell
python -m ipykernel install --user --name ml_assignment --display-name "Python (ML Assignment)"
```

### 3. Launching Jupyter Lab or Notebook
```powershell
jupyter lab
# OR
jupyter notebook
```
Open notebooks from `notebooks/Machine-Learning/` or `notebooks/Data-Mining/`. All 24
notebooks (11 ML + 12 DM + the combined `00_all_12_assignments.ipynb`) are pre-executed with
their outputs saved.

### 4. Re-executing a notebook via command line
```powershell
jupyter nbconvert --to notebook --execute notebooks/Data-Mining/01_error_detection_and_fixing.ipynb --inplace
```

### 5. Exporting PDFs
```powershell
python scripts/export_pdf.py                       # all notebooks + both combined PDFs
python scripts/export_pdf.py Data-Mining            # 12 DM PDFs + DM combined PDF (from 00_all_12_assignments.ipynb)
python scripts/export_pdf.py Machine-Learning       # 11 ML PDFs + ML combined PDF
```
Each category receives individual A4 PDFs plus its own `00_combined_all_notebooks.pdf`.
The Machine-Learning combined PDF joins the 11 notebook exports (43 pp); the Data-Mining
combined PDF is printed directly from `00_all_12_assignments.ipynb` (46 pp, imports once,
no cover page) with a compact-yet-airy stylesheet: 12px body, 11px code & output, and a
74mm plot cap (plots fill the page width so figure text stays legible). The decision-tree
figure is drawn compactly at full depth: split rule on internal nodes, short class name
(`Yes` = Disease, `No` = No disease) on leaves.
Export uses `nbconvert` to HTML and Chrome's DevTools Protocol (`Page.printToPDF`) with
MathJax for LaTeX typesetting.
