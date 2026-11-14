
from pathlib import Path
import pandas as pd

# Project root directory
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Processed dataset directory
DATASET_DIR = PROJECT_DIR / "dataset" / "processed"

# All six banking datasets
dataset_files = {
    "BRANCHES": "branches.csv",
    "CUSTOMERS": "customers.csv",
    "ACCOUNTS": "accounts.csv",
    "TRANSACTIONS": "transactions.csv",
    "LOANS": "loans.csv",
    "CARDS": "cards.csv"
}

print("=" * 70)
print("BANKING DATASET SCHEMA INSPECTION")
print("=" * 70)

for table_name, file_name in dataset_files.items():

    file_path = DATASET_DIR / file_name

    print(f"\n\n{'=' * 70}")
    print(f"TABLE: {table_name}")
    print(f"{'=' * 70}")

    if not file_path.exists():
        print(f"FILE NOT FOUND: {file_path}")
        continue

    # Load CSV file
    df = pd.read_csv(file_path)

    # Dataset dimensions
    print("\nDataset Shape:", df.shape)

    # Column names
    print("\nColumn Names:")
    print(df.columns.tolist())

    # Data types
    print("\nColumn Data Types:")
    print(df.dtypes)

    # Missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # First two records
    print("\nSample Records:")
    print(df.head(2).to_string(index=False))

print("\n\nSCHEMA INSPECTION COMPLETED!")
