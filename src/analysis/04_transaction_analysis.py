
from pathlib import Path
import pandas as pd

# PROJECT DIRECTORY
PROJECT_DIR = Path(__file__).resolve().parents[2]

# DATASET PATH
DATASET_PATH = PROJECT_DIR / "dataset" / "processed" / "transactions.csv"

# LOAD DATASET
transactions = pd.read_csv(DATASET_PATH)

# TRANSACTION DATASET OVERVIEW
print("\n========== TRANSACTION DATASET OVERVIEW ==========")

print("\nDataset Shape:")
print(transactions.shape)

print("\nFirst 5 Records:")
print(transactions.head())

print("\nDataset Information:")
transactions.info()

print("\nStatistical Summary:")
print(transactions.describe(include="all"))







# STEP 2: TOTAL TRANSACTIONS ANALYSIS

total_transactions = transactions["TransactionID"].nunique()

print("\n========== TOTAL TRANSACTIONS ANALYSIS ==========")

print(f"\nTotal Transactions: {total_transactions}")

print("\nUnique Transaction IDs:")
print(transactions["TransactionID"].nunique())




# STEP 3: TRANSACTION AMOUNT ANALYSIS

total_transaction_amount = transactions["Amount"].sum()

positive_transactions = (transactions["Amount"] > 0).sum()

negative_transactions = (transactions["Amount"] < 0).sum()

zero_transactions = (transactions["Amount"] == 0).sum()

print("\n========== TRANSACTION AMOUNT ANALYSIS ==========")

print(f"\nTotal Transaction Amount: ₹{total_transaction_amount:,.2f}")

print(f"\nPositive Amount Transactions: {positive_transactions}")

print(f"Negative Amount Transactions: {negative_transactions}")

print(f"Zero Amount Transactions: {zero_transactions}")








# STEP 4: AVERAGE & MEDIAN TRANSACTION AMOUNT

average_transaction_amount = transactions["Amount"].mean()

median_transaction_amount = transactions["Amount"].median()

print("\n========== AVERAGE & MEDIAN TRANSACTION AMOUNT ==========")

print(f"\nAverage Transaction Amount: ₹{average_transaction_amount:,.2f}")

print(f"Median Transaction Amount: ₹{median_transaction_amount:,.2f}")










# STEP 5: MINIMUM & MAXIMUM TRANSACTION AMOUNT

minimum_transaction_amount = transactions["Amount"].min()

maximum_transaction_amount = transactions["Amount"].max()

print("\n========== MINIMUM & MAXIMUM TRANSACTION AMOUNT ==========")

print(f"\nMinimum Transaction Amount: ₹{minimum_transaction_amount:,.2f}")

print(f"Maximum Transaction Amount: ₹{maximum_transaction_amount:,.2f}")





# STEP 6: TRANSACTION TYPE DISTRIBUTION

transaction_type_counts = transactions["TransactionType"].value_counts()

print("\n========== TRANSACTION TYPE DISTRIBUTION ==========")

print("\nTransaction Type Counts:")
print(transaction_type_counts)

print("\nTransaction Type Percentages:")
print((transactions["TransactionType"].value_counts(normalize=True) * 100).round(2))





# STEP 7: TRANSACTION STATUS DISTRIBUTION

transaction_status_counts = transactions["TransactionStatus"].value_counts()

transaction_status_percentages = (
    transactions["TransactionStatus"]
    .value_counts(normalize=True) * 100
).round(2)

print("\n========== TRANSACTION STATUS DISTRIBUTION ==========")

print("\nTransaction Status Counts:")
print(transaction_status_counts)

print("\nTransaction Status Percentages:")
print(transaction_status_percentages)








# STEP 8: TRANSACTION CHANNEL DISTRIBUTION

channel_counts = transactions["Channel"].value_counts()

channel_percentages = (
    transactions["Channel"]
    .value_counts(normalize=True) * 100
).round(2)

print("\n========== TRANSACTION CHANNEL DISTRIBUTION ==========")

print("\nChannel Counts:")
print(channel_counts)

print("\nChannel Percentages:")
print(channel_percentages)







# STEP 9: MONTHLY TRANSACTION ANALYSIS

transactions["TransactionDate"] = pd.to_datetime(
    transactions["TransactionDate"]
)

transactions["TransactionMonth"] = (
    transactions["TransactionDate"].dt.month
)

monthly_transaction_counts = (
    transactions["TransactionMonth"].value_counts().sort_index()
)

print("\n========== MONTHLY TRANSACTION ANALYSIS ==========")

print("\nMonthly Transaction Counts:")
print(monthly_transaction_counts)








# STEP 10: YEARLY TRANSACTION ANALYSIS

transactions["TransactionYear"] = (
    transactions["TransactionDate"].dt.year
)

yearly_transaction_counts = (
    transactions["TransactionYear"].value_counts().sort_index()
)

print("\n========== YEARLY TRANSACTION ANALYSIS ==========")

print("\nYearly Transaction Counts:")
print(yearly_transaction_counts)











# STEP 11: MONTHLY TRANSACTION AMOUNT ANALYSIS

monthly_transaction_amount = (
    transactions.groupby("TransactionMonth")["Amount"]
    .sum()
)

print("\n========== MONTHLY TRANSACTION AMOUNT ANALYSIS ==========")

print("\nMonthly Transaction Amount:")
print(monthly_transaction_amount.round(2))

print("\nMonth with Highest Transaction Amount:")
print(monthly_transaction_amount.idxmax())

print("\nHighest Monthly Transaction Amount:")
print(f"₹{monthly_transaction_amount.max():,.2f}")


print("\nMonth with Lowest Transaction Amount:")
print(monthly_transaction_amount.idxmin())

print("\nLowest Monthly Transaction Amount:")
print(f"₹{monthly_transaction_amount.min():,.2f}")














# STEP 12: CUSTOMER-WISE TRANSACTION ANALYSIS

accounts_path = PROJECT_DIR / "dataset" / "processed" / "accounts.csv"

accounts = pd.read_csv(accounts_path)

customer_transactions = transactions.merge(
    accounts[["AccountID", "CustomerID"]],
    on="AccountID",
    how="left"
)

customer_transaction_summary = (
    customer_transactions.groupby("CustomerID")
    .agg(
        TotalTransactions=("TransactionID", "count"),
        TotalTransactionAmount=("Amount", "sum")
    )
    .sort_values("TotalTransactionAmount", ascending=False)
)

print("\n========== CUSTOMER-WISE TRANSACTION ANALYSIS ==========")

print("\nTop 10 Customers by Transaction Amount:")
print(customer_transaction_summary.head(10))

print("\nTotal Unique Customers with Transactions:")
print(customer_transactions["CustomerID"].nunique())

print("\nCustomer with Highest Transaction Amount:")
print(customer_transaction_summary["TotalTransactionAmount"].idxmax())

print("\nHighest Customer Transaction Amount:")
print(
    f"₹{customer_transaction_summary['TotalTransactionAmount'].max():,.2f}"
)









# STEP 13: BRANCH-WISE TRANSACTION ANALYSIS

branches_path = PROJECT_DIR / "dataset" / "processed" / "branches.csv"

branches = pd.read_csv(branches_path)

branch_transactions = transactions.merge(
    accounts[["AccountID", "BranchID"]],
    on="AccountID",
    how="left"
)

branch_transactions = branch_transactions.merge(
    branches[["BranchID", "BranchName", "City", "Region"]],
    on="BranchID",
    how="left"
)

branch_transaction_summary = (
    branch_transactions.groupby(
        ["BranchID", "BranchName", "City", "Region"]
    )
    .agg(
        TotalTransactions=("TransactionID", "count"),
        TotalTransactionAmount=("Amount", "sum")
    )
    .sort_values("TotalTransactionAmount", ascending=False)
)

print("\n========== BRANCH-WISE TRANSACTION ANALYSIS ==========")

print("\nTop 10 Branches by Transaction Amount:")
print(branch_transaction_summary.head(10))

print("\nTotal Branches with Transactions:")
print(branch_transactions["BranchID"].nunique())

print("\nBranch with Highest Transaction Amount:")
print(branch_transaction_summary["TotalTransactionAmount"].idxmax())

print("\nHighest Branch Transaction Amount:")
print(
    f"₹{branch_transaction_summary['TotalTransactionAmount'].max():,.2f}"
)









# STEP 14: ACCOUNT-WISE TRANSACTION ANALYSIS

account_transaction_summary = (
    transactions.groupby("AccountID")
    .agg(
        TotalTransactions=("TransactionID", "count"),
        TotalTransactionAmount=("Amount", "sum"),
        AverageTransactionAmount=("Amount", "mean")
    )
    .sort_values("TotalTransactionAmount", ascending=False)
)

print("\n========== ACCOUNT-WISE TRANSACTION ANALYSIS ==========")

print("\nTop 10 Accounts by Transaction Amount:")
print(account_transaction_summary.head(10).round(2))

print("\nTotal Unique Accounts with Transactions:")
print(transactions["AccountID"].nunique())

print("\nAccount with Highest Transaction Amount:")
print(account_transaction_summary["TotalTransactionAmount"].idxmax())

print("\nHighest Account Transaction Amount:")
print(
    f"₹{account_transaction_summary['TotalTransactionAmount'].max():,.2f}"
)










# STEP 15: HIGH-VALUE TRANSACTION ANALYSIS

high_value_threshold = transactions["Amount"].quantile(0.90)

high_value_transactions = transactions[
    transactions["Amount"] >= high_value_threshold
]

print("\n========== HIGH-VALUE TRANSACTION ANALYSIS ==========")

print(f"\n90th Percentile Threshold: ₹{high_value_threshold:,.2f}")

print("\nTotal High-Value Transactions:")
print(len(high_value_transactions))

print("\nHigh-Value Transaction Percentage:")
print(
    f"{(len(high_value_transactions) / len(transactions)) * 100:.2f}%"
)

print("\nAverage High-Value Transaction Amount:")
print(f"₹{high_value_transactions['Amount'].mean():,.2f}")

print("\nTop 10 High-Value Transactions:")
print(
    high_value_transactions[
        ["TransactionID", "AccountID", "TransactionDate", "TransactionType", "Amount"]
    ]
    .sort_values("Amount", ascending=False)
    .head(10)
    .to_string(index=False)
)









# STEP 16: TRANSACTION TYPE VS TRANSACTION STATUS

transaction_type_status = pd.crosstab(
    transactions["TransactionType"],
    transactions["TransactionStatus"]
)

print("\n========== TRANSACTION TYPE VS TRANSACTION STATUS ==========")

print("\nTransaction Type vs Status:")
print(transaction_type_status)

print("\nTransaction Type-wise Total:")
print(transaction_type_status.sum(axis=1))

print("\nTransaction Status-wise Total:")
print(transaction_type_status.sum(axis=0))









# STEP 17: TRANSACTION CHANNEL VS TRANSACTION STATUS

channel_status = pd.crosstab(
    transactions["Channel"],
    transactions["TransactionStatus"]
)

print("\n========== TRANSACTION CHANNEL VS TRANSACTION STATUS ==========")

print("\nChannel vs Transaction Status:")
print(channel_status)

print("\nChannel-wise Total Transactions:")
print(channel_status.sum(axis=1))

print("\nChannel-wise Failure Rate (%):")
channel_failure_rate = (
    channel_status["Failed"] / channel_status.sum(axis=1) * 100
).round(2)

print(channel_failure_rate)

print("\nChannel with Highest Failure Rate:")
print(channel_failure_rate.idxmax())

print("\nHighest Channel Failure Rate:")
print(f"{channel_failure_rate.max():.2f}%")









# STEP 18: FINAL TRANSACTION BUSINESS INSIGHTS

total_transactions = transactions["TransactionID"].nunique()

total_transaction_amount = transactions["Amount"].sum()

average_transaction_amount = transactions["Amount"].mean()

median_transaction_amount = transactions["Amount"].median()

most_common_transaction_type = transactions["TransactionType"].mode()[0]

most_common_transaction_status = transactions["TransactionStatus"].mode()[0]

most_used_channel = transactions["Channel"].mode()[0]

highest_transaction_year = yearly_transaction_counts.idxmax()

highest_transaction_month = monthly_transaction_counts.idxmax()

highest_transaction_customer = customer_transaction_summary[
    "TotalTransactionAmount"
].idxmax()

highest_transaction_branch = branch_transaction_summary[
    "TotalTransactionAmount"
].idxmax()

highest_transaction_account = account_transaction_summary[
    "TotalTransactionAmount"
].idxmax()

highest_failure_channel = channel_failure_rate.idxmax()

print("\n========== FINAL TRANSACTION BUSINESS INSIGHTS ==========")

print(f"Total Transactions: {total_transactions:,}")

print(f"Total Transaction Amount: ₹{total_transaction_amount:,.2f}")

print(f"Average Transaction Amount: ₹{average_transaction_amount:,.2f}")

print(f"Median Transaction Amount: ₹{median_transaction_amount:,.2f}")

print(f"Most Common Transaction Type: {most_common_transaction_type}")

print(f"Most Common Transaction Status: {most_common_transaction_status}")

print(f"Most Used Banking Channel: {most_used_channel}")

print(f"Year with Highest Transactions: {highest_transaction_year}")

print(f"Month with Highest Transactions: {highest_transaction_month}")

print(f"Customer with Highest Transaction Amount: {highest_transaction_customer}")

print(f"Branch with Highest Transaction Amount: {highest_transaction_branch[0]}")

print(f"Account with Highest Transaction Amount: {highest_transaction_account}")

print(f"Channel with Highest Failure Rate: {highest_failure_channel}")

print(f"Highest Channel Failure Rate: {channel_failure_rate.max():.2f}%")