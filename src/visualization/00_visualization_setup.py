
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# PROJECT DIRECTORY
PROJECT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

# PROCESSED DATA DIRECTORY
PROCESSED_DATA_DIR = os.path.join(
    PROJECT_DIR, "dataset", "processed"
)

# FIGURES OUTPUT DIRECTORY
FIGURES_DIR = os.path.join(
    PROJECT_DIR, "reports", "figures"
)

# CREATE FIGURES DIRECTORY IF NOT EXISTS
os.makedirs(FIGURES_DIR, exist_ok=True)

# SET VISUALIZATION STYLE
sns.set_theme(style="whitegrid", palette="deep")

# SET DEFAULT FIGURE SIZE
plt.rcParams["figure.figsize"] = (10, 6)

# LOAD ALL DATASETS
customers = pd.read_csv(
    os.path.join(PROCESSED_DATA_DIR, "customers.csv")
)

accounts = pd.read_csv(
    os.path.join(PROCESSED_DATA_DIR, "accounts.csv")
)

branches = pd.read_csv(
    os.path.join(PROCESSED_DATA_DIR, "branches.csv")
)

transactions = pd.read_csv(
    os.path.join(PROCESSED_DATA_DIR, "transactions.csv")
)

loans = pd.read_csv(
    os.path.join(PROCESSED_DATA_DIR, "loans.csv")
)

cards = pd.read_csv(
    os.path.join(PROCESSED_DATA_DIR, "cards.csv")
)

# DATASET SHAPE VALIDATION
datasets = {
    "Customers": customers,
    "Accounts": accounts,
    "Branches": branches,
    "Transactions": transactions,
    "Loans": loans,
    "Cards": cards
}

print("\n========== VISUALIZATION ENVIRONMENT ==========")
print("Project Directory:", PROJECT_DIR)
print("Processed Data Directory:", PROCESSED_DATA_DIR)
print("Figures Directory:", FIGURES_DIR)

print("\n========== DATASET SHAPE VALIDATION ==========")

for name, dataframe in datasets.items():
    print(f"{name}: {dataframe.shape}")

print("\nVisualization Environment Setup Completed Successfully!")
