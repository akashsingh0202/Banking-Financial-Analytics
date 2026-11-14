
from pathlib import Path
import pandas as pd


# Project Directory
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Account Dataset Path
DATASET_PATH = PROJECT_DIR / "dataset" / "processed" / "accounts.csv"

# Load Account Dataset
accounts = pd.read_csv(DATASET_PATH)


print("\n========== ACCOUNT DATASET OVERVIEW ==========")

print("\nDataset Shape:")
print(accounts.shape)

print("\nFirst 5 Records:")
print(accounts.head())

print("\nDataset Information:")
accounts.info()

print("\nStatistical Summary:")
print(accounts.describe(include="all"))





# STEP 2: TOTAL ACCOUNTS ANALYSIS

total_accounts = accounts["AccountID"].nunique()

print("\n========== TOTAL ACCOUNTS ANALYSIS ==========")

print(f"Total Accounts: {total_accounts}")






# STEP 3: UNIQUE CUSTOMERS WITH ACCOUNTS

unique_customers = accounts["CustomerID"].nunique()

print("\n========== UNIQUE CUSTOMERS WITH ACCOUNTS ==========")

print(f"Unique Customers: {unique_customers}")







# STEP 4: ACCOUNTS PER CUSTOMER ANALYSIS

accounts_per_customer = accounts.groupby("CustomerID")["AccountID"].nunique()

print("\n========== ACCOUNTS PER CUSTOMER ANALYSIS ==========")

print("\nFirst 10 Customers and Their Account Counts:")
print(accounts_per_customer.head(10))

print("\nAverage Accounts per Customer:")
print(round(accounts_per_customer.mean(), 2))

print("\nMaximum Accounts Owned by a Customer:")
print(accounts_per_customer.max())

print("\nCustomers with Multiple Accounts:")
print((accounts_per_customer > 1).sum())






# STEP 5: ACCOUNT TYPE DISTRIBUTION

account_type_counts = accounts["AccountType"].value_counts()

print("\n========== ACCOUNT TYPE DISTRIBUTION ==========")

print("\nAccount Type-wise Count:")
print(account_type_counts)






# STEP 6: ACCOUNT TYPE PERCENTAGE ANALYSIS

account_type_percentage = (
    accounts["AccountType"].value_counts(normalize=True) * 100
)

print("\n========== ACCOUNT TYPE PERCENTAGE ANALYSIS ==========")

print("\nAccount Type-wise Percentage:")
print(account_type_percentage.round(2))





# STEP 7: ACCOUNT STATUS DISTRIBUTION

account_status_counts = accounts["AccountStatus"].value_counts()

print("\n========== ACCOUNT STATUS DISTRIBUTION ==========")

print("\nAccount Status-wise Count:")
print(account_status_counts)






# STEP 8: ACTIVE VS NON-ACTIVE ACCOUNTS ANALYSIS

active_accounts = (accounts["AccountStatus"] == "Active").sum()

non_active_accounts = (accounts["AccountStatus"] != "Active").sum()

total_accounts = accounts["AccountID"].nunique()

active_percentage = (active_accounts / total_accounts) * 100

non_active_percentage = (non_active_accounts / total_accounts) * 100


print("\n========== ACTIVE VS NON-ACTIVE ACCOUNTS ANALYSIS ==========")

print(f"\nActive Accounts: {active_accounts}")
print(f"Non-Active Accounts: {non_active_accounts}")

print(f"\nActive Accounts Percentage: {active_percentage:.2f}%")
print(f"Non-Active Accounts Percentage: {non_active_percentage:.2f}%")







# STEP 9: ACCOUNT BALANCE ANALYSIS

average_balance = accounts["CurrentBalance"].mean()

median_balance = accounts["CurrentBalance"].median()

minimum_balance = accounts["CurrentBalance"].min()

maximum_balance = accounts["CurrentBalance"].max()

total_balance = accounts["CurrentBalance"].sum()


print("\n========== ACCOUNT BALANCE ANALYSIS ==========")

print(f"\nAverage Account Balance: {average_balance:,.2f}")

print(f"Median Account Balance: {median_balance:,.2f}")

print(f"Minimum Account Balance: {minimum_balance:,.2f}")

print(f"Maximum Account Balance: {maximum_balance:,.2f}")

print(f"Total Account Balance: {total_balance:,.2f}")







# STEP 10: TOTAL BANK DEPOSITS ANALYSIS

deposits_by_account_type = (
    accounts.groupby("AccountType")["CurrentBalance"].sum()
)

print("\n========== TOTAL DEPOSITS BY ACCOUNT TYPE ==========")

print("\nAccount Type-wise Total Deposits:")
print(deposits_by_account_type.round(2))

print("\nAccount Type with Highest Deposits:")
print(deposits_by_account_type.idxmax())

print("\nHighest Deposit Amount:")
print(f"₹{deposits_by_account_type.max():,.2f}")






# STEP 11: BALANCE-WISE ACCOUNT SEGMENTATION

bins = [0, 10000, 50000, 100000, float("inf")]

labels = [
    "Low Balance",
    "Medium Balance",
    "High Balance",
    "Very High Balance"
]

accounts["BalanceCategory"] = pd.cut(
    accounts["CurrentBalance"],
    bins=bins,
    labels=labels
)

balance_category_counts = accounts["BalanceCategory"].value_counts().sort_index()

print("\n========== BALANCE-WISE ACCOUNT SEGMENTATION ==========")

print("\nBalance Category-wise Account Count:")
print(balance_category_counts)

print("\nBalance Category-wise Percentage:")
print(
    (balance_category_counts / len(accounts) * 100).round(2)
)






# STEP 12: BRANCH-WISE ACCOUNT DISTRIBUTION

branch_account_counts = accounts["BranchID"].value_counts()

print("\n========== BRANCH-WISE ACCOUNT DISTRIBUTION ==========")

print("\nTop 10 Branches by Account Count:")
print(branch_account_counts.head(10))

print("\nBranch with Highest Accounts:")
print(branch_account_counts.idxmax())

print("\nHighest Account Count:")
print(branch_account_counts.max())

print("\nTotal Number of Branches:")
print(accounts["BranchID"].nunique())






# STEP 13: ACCOUNT OPENING YEAR ANALYSIS

accounts["OpeningDate"] = pd.to_datetime(accounts["OpeningDate"])

accounts["OpeningYear"] = accounts["OpeningDate"].dt.year

yearly_account_counts = accounts["OpeningYear"].value_counts().sort_index()

print("\n========== ACCOUNT OPENING YEAR ANALYSIS ==========")

print("\nYear-wise New Accounts:")
print(yearly_account_counts)

print("\nYear with Highest Account Openings:")
print(yearly_account_counts.idxmax())

print("\nHighest Number of Account Openings:")
print(yearly_account_counts.max())







# STEP 14: ACCOUNT TYPE VS ACCOUNT STATUS ANALYSIS

account_type_status = pd.crosstab(
    accounts["AccountType"],
    accounts["AccountStatus"]
)

print("\n========== ACCOUNT TYPE VS ACCOUNT STATUS ANALYSIS ==========")

print("\nAccount Type vs Account Status:")
print(account_type_status)

print("\nAccount Type-wise Total Accounts:")
print(account_type_status.sum(axis=1))






# STEP 15: FINAL ACCOUNT BUSINESS INSIGHTS

print("\n========== FINAL ACCOUNT BUSINESS INSIGHTS ==========")

print(f"Total Accounts: {accounts['AccountID'].nunique()}")

print(f"Unique Customers: {accounts['CustomerID'].nunique()}")

print(f"Average Account Balance: ₹{accounts['CurrentBalance'].mean():,.2f}")

print(f"Total Account Balance: ₹{accounts['CurrentBalance'].sum():,.2f}")

print(f"Most Common Account Type: {accounts['AccountType'].mode()[0]}")

print(f"Most Common Account Status: {accounts['AccountStatus'].mode()[0]}")

print(f"Branch with Highest Accounts: {accounts['BranchID'].value_counts().idxmax()}")

print(f"Year with Highest Account Openings: {accounts['OpeningYear'].value_counts().idxmax()}")

print(f"Balance Category with Most Accounts: {accounts['BalanceCategory'].value_counts().idxmax()}")
