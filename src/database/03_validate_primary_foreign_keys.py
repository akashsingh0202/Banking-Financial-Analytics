
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. PROJECT PATH
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[2]
DATASET_DIR = PROJECT_DIR / "dataset" / "processed"

# --------------------------------------------------
# 2. LOAD ALL DATASETS
# --------------------------------------------------

branches = pd.read_csv(DATASET_DIR / "branches.csv")
customers = pd.read_csv(DATASET_DIR / "customers.csv")
accounts = pd.read_csv(DATASET_DIR / "accounts.csv")
transactions = pd.read_csv(DATASET_DIR / "transactions.csv")
loans = pd.read_csv(DATASET_DIR / "loans.csv")
cards = pd.read_csv(DATASET_DIR / "cards.csv")

datasets = {
    "BRANCHES": branches,
    "CUSTOMERS": customers,
    "ACCOUNTS": accounts,
    "TRANSACTIONS": transactions,
    "LOANS": loans,
    "CARDS": cards
}

# --------------------------------------------------
# 3. PRIMARY KEY VALIDATION
# --------------------------------------------------

primary_keys = {
    "BRANCHES": ("BranchID", branches),
    "CUSTOMERS": ("CustomerID", customers),
    "ACCOUNTS": ("AccountID", accounts),
    "TRANSACTIONS": ("TransactionID", transactions),
    "LOANS": ("LoanID", loans),
    "CARDS": ("CardID", cards)
}

print("=" * 70)
print("PRIMARY KEY VALIDATION")
print("=" * 70)

for table_name, (column, df) in primary_keys.items():

    null_count = df[column].isnull().sum()
    duplicate_count = df[column].duplicated().sum()

    print(f"\nTable: {table_name}")
    print(f"Primary Key Column: {column}")
    print(f"NULL Values: {null_count}")
    print(f"Duplicate Values: {duplicate_count}")

    if null_count == 0 and duplicate_count == 0:
        print("PRIMARY KEY STATUS: VALID")
    else:
        print("PRIMARY KEY STATUS: INVALID")

# --------------------------------------------------
# 4. FOREIGN KEY VALIDATION
# --------------------------------------------------

foreign_keys = [
    ("ACCOUNTS", accounts, "CustomerID", "CUSTOMERS", customers, "CustomerID"),
    ("ACCOUNTS", accounts, "BranchID", "BRANCHES", branches, "BranchID"),

    ("TRANSACTIONS", transactions, "AccountID", "ACCOUNTS", accounts, "AccountID"),

    ("LOANS", loans, "CustomerID", "CUSTOMERS", customers, "CustomerID"),
    ("LOANS", loans, "AccountID", "ACCOUNTS", accounts, "AccountID"),
    ("LOANS", loans, "BranchID", "BRANCHES", branches, "BranchID"),

    ("CARDS", cards, "CustomerID", "CUSTOMERS", customers, "CustomerID"),
    ("CARDS", cards, "AccountID", "ACCOUNTS", accounts, "AccountID")
]

print("\n\n" + "=" * 70)
print("FOREIGN KEY VALIDATION")
print("=" * 70)

for child_name, child_df, child_column, parent_name, parent_df, parent_column in foreign_keys:

    child_values = child_df[child_column].dropna()
    parent_values = parent_df[parent_column].dropna()

    invalid_ids = child_values[
        ~child_values.isin(parent_values)
    ]

    print(f"\nRelationship: {child_name}.{child_column}")
    print(f"References: {parent_name}.{parent_column}")
    print(f"Total Records Checked: {len(child_values)}")
    print(f"Invalid Foreign Keys: {len(invalid_ids)}")

    if len(invalid_ids) == 0:
        print("FOREIGN KEY STATUS: VALID")
    else:
        print("FOREIGN KEY STATUS: INVALID")
        print("Sample Invalid IDs:", invalid_ids.head(5).tolist())

# --------------------------------------------------
# 5. ADDITIONAL RELATIONSHIP CONSISTENCY CHECKS
# --------------------------------------------------

print("\n\n" + "=" * 70)
print("RELATIONSHIP CONSISTENCY CHECKS")
print("=" * 70)

# Check whether loan customer and account belong together

loan_account_check = loans.merge(
    accounts[["AccountID", "CustomerID"]],
    on="AccountID",
    how="left",
    suffixes=("_loan", "_account")
)

invalid_loan_customers = loan_account_check[
    loan_account_check["CustomerID_loan"]
    != loan_account_check["CustomerID_account"]
]

print("\nLoan Customer-Account Mismatches:",
      len(invalid_loan_customers))

# Check whether card customer and account belong together

card_account_check = cards.merge(
    accounts[["AccountID", "CustomerID"]],
    on="AccountID",
    how="left",
    suffixes=("_card", "_account")
)

invalid_card_customers = card_account_check[
    card_account_check["CustomerID_card"]
    != card_account_check["CustomerID_account"]
]

print("Card Customer-Account Mismatches:",
      len(invalid_card_customers))

# Check whether loan branch matches account branch

loan_branch_check = loans.merge(
    accounts[["AccountID", "BranchID"]],
    on="AccountID",
    how="left",
    suffixes=("_loan", "_account")
)

invalid_loan_branches = loan_branch_check[
    loan_branch_check["BranchID_loan"]
    != loan_branch_check["BranchID_account"]
]

print("Loan Account-Branch Mismatches:",
      len(invalid_loan_branches))


# --------------------------------------------------
# 7. INVESTIGATE LOAN BRANCH MISMATCHES
# --------------------------------------------------

print("\n\n" + "=" * 70)
print("LOAN BRANCH MISMATCH INVESTIGATION")
print("=" * 70)

# Display first 15 mismatched loan records
print("\nSample Mismatched Loan Records:\n")

print(
    invalid_loan_branches[
        [
            "LoanID",
            "CustomerID",
            "AccountID",
            "BranchID_loan",
            "BranchID_account"
        ]
    ].head(15).to_string(index=False)
)

# Count matching and mismatching branch records
matching_branches = (
    loans["BranchID"].values
    == loans.merge(
        accounts[["AccountID", "BranchID"]],
        on="AccountID",
        how="left",
        suffixes=("_loan", "_account")
    )["BranchID_account"].values
).sum()

print("\nMatching Loan and Account Branches:", matching_branches)
print("Mismatching Loan and Account Branches:",
      len(invalid_loan_branches))


# --------------------------------------------------
# 6. FINAL SUMMARY
# --------------------------------------------------

print("\n\n" + "=" * 70)
print("PRIMARY KEY AND FOREIGN KEY VALIDATION COMPLETED")
print("=" * 70)
