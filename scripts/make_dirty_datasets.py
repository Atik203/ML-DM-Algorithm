"""Reproduce the documented dirty / noisy CSVs for assignments 01 and 02.

Both files are derived from the real Mall Customers dataset with a fixed seed,
so the injected errors and noise are fully reproducible.
"""
from pathlib import Path
import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data" / "Data-Mining"
clean = pd.read_csv(DATA / "mall_customers.csv")
rng = np.random.RandomState(42)

# ---------- Assignment 01: dirty data with documented error types ----------
dirty = clean.copy()

# 1. Missing values (NaN)
for col, idx in [("Age", [3, 19, 42, 88, 111, 150, 180]),
                 ("Annual Income (k$)", [7, 33, 71, 122, 167]),
                 ("Spending Score (1-100)", [12, 55, 99, 174]),
                 ("Gender", [21, 64, 133])]:
    dirty.loc[idx, col] = np.nan

# 2. Out-of-range numeric values (data-entry typos)
dirty.loc[10, "Age"] = -5
dirty.loc[57, "Age"] = 250
dirty.loc[26, "Annual Income (k$)"] = -12
dirty.loc[91, "Annual Income (k$)"] = 999
dirty.loc[45, "Spending Score (1-100)"] = -3
dirty.loc[138, "Spending Score (1-100)"] = 145

# 3. Corrupted non-numeric strings in numeric columns
dirty["Annual Income (k$)"] = dirty["Annual Income (k$)"].astype(object)
dirty["Spending Score (1-100)"] = dirty["Spending Score (1-100)"].astype(object)
dirty.loc[74, "Annual Income (k$)"] = "15k"
dirty.loc[161, "Spending Score (1-100)"] = "N/A"

# 4. Inconsistent categorical labels + stray whitespace
dirty.loc[[0, 5, 30, 95], "Gender"] = "male"
dirty.loc[[15, 40], "Gender"] = "M"
dirty.loc[[50, 80, 130], "Gender"] = "F"
dirty.loc[[25, 70], "Gender"] = "  Female "
dirty.loc[105, "Gender"] = "?"
dirty.loc[155, "Gender"] = "MALE "

# 5. Exact duplicate records appended
dirty = pd.concat([dirty, dirty.iloc[[1, 1, 8, 44, 44, 120]]], ignore_index=True)
dirty = dirty.iloc[rng.permutation(len(dirty))].reset_index(drop=True)
dirty.to_csv(DATA / "mall_customers_dirty.csv", index=False)
print("wrote mall_customers_dirty.csv", dirty.shape)

# ---------- Assignment 02: noise/outliers injected into real data ----------
noisy = clean[["CustomerID", "Age", "Annual Income (k$)", "Spending Score (1-100)"]].copy()
noisy["Annual Income (k$)"] = noisy["Annual Income (k$)"].astype(float)
noisy["Spending Score (1-100)"] = noisy["Spending Score (1-100)"].astype(float)
noisy["Injected_Noise"] = 0

# 12 injected extreme outliers (clear ground truth for detection recall)
outlier_rows = [4, 17, 29, 48, 63, 77, 92, 108, 121, 145, 166, 188]
for j, idx in enumerate(outlier_rows):
    if j % 3 == 0:
        noisy.loc[idx, "Annual Income (k$)"] = 240 + 10 * j
    elif j % 3 == 1:
        noisy.loc[idx, "Spending Score (1-100)"] = 160 + 4 * j
    else:
        noisy.loc[idx, "Age"] = 95 + j
    noisy.loc[idx, "Injected_Noise"] = 1

# Mild uniform measurement noise on 8% of normal rows (subtle noise)
noise_idx = rng.choice([i for i in range(len(noisy)) if i not in outlier_rows], size=16, replace=False)
noisy.loc[noise_idx, "Annual Income (k$)"] += rng.normal(0, 18, size=16)
noisy.loc[noise_idx, "Spending Score (1-100)"] += rng.normal(0, 15, size=16)
noisy["Annual Income (k$)"] = noisy["Annual Income (k$)"].round(2)
noisy["Spending Score (1-100)"] = noisy["Spending Score (1-100)"].round(2)
noisy.to_csv(DATA / "mall_customers_noisy.csv", index=False)
print("wrote mall_customers_noisy.csv", noisy.shape, "injected outliers:", int(noisy["Injected_Noise"].sum()))
