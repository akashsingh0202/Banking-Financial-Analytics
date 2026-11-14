
# ==========================================
# BANKING & FINANCIAL ANALYTICS
# LOANS ANALYSIS
# ==========================================

import pandas as pd
from pathlib import Path

# STEP 1: LOAN DATASET OVERVIEW

# Project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Processed dataset directory
DATA_DIR = BASE_DIR / "dataset" / "processed"

# Load loan dataset
loans = pd.read_csv(DATA_DIR / "loans.csv")

# Dataset overview
print("\n========== LOAN DATASET OVERVIEW ==========")

# Dataset dimensions
print("\nDataset Shape:")
print(loans.shape)

# First five records
print("\nFirst 5 Records:")
print(loans.head())

# Column names
print("\nDataset Columns:")
print(loans.columns.tolist())

# Data types
print("\nDataset Data Types:")
print(loans.dtypes)

# Missing values
print("\nMissing Values:")
print(loans.isnull().sum())

# Duplicate records
print("\nDuplicate Rows:")
print(loans.duplicated().sum())

# Unique values in each column
print("\nUnique Values:")
print(loans.nunique())

# Basic statistical summary
print("\nNumerical Statistical Summary:")
print(loans.describe())

# Categorical statistical summary
print("\nCategorical Statistical Summary:")
print(loans.describe(include="str"))







# STEP 2: TOTAL LOANS ANALYSIS

# Total number of loan records
total_loans = len(loans)

# Unique loan IDs
unique_loan_ids = loans["LoanID"].nunique()

# Unique customers
unique_customers = loans["CustomerID"].nunique()

# Unique accounts
unique_accounts = loans["AccountID"].nunique()

# Unique branches
unique_branches = loans["BranchID"].nunique()

# Count loans for each customer
loans_per_customer = loans.groupby("CustomerID")["LoanID"].count()

# Customers having multiple loans
customers_multiple_loans = (loans_per_customer > 1).sum()

# Maximum loans taken by a single customer
maximum_loans_per_customer = loans_per_customer.max()

print("\n========== TOTAL LOANS ANALYSIS ==========")

print(f"Total Loans: {total_loans:,}")

print(f"Unique Loan IDs: {unique_loan_ids:,}")

print(f"Unique Customers: {unique_customers:,}")

print(f"Unique Accounts: {unique_accounts:,}")

print(f"Unique Branches: {unique_branches:,}")

print(f"Customers with Multiple Loans: {customers_multiple_loans:,}")

print(f"Maximum Loans by a Single Customer: {maximum_loans_per_customer}")







# STEP 3: LOAN AMOUNT ANALYSIS

# Total loan amount
total_loan_amount = loans["LoanAmount"].sum()

# Average loan amount
average_loan_amount = loans["LoanAmount"].mean()

# Median loan amount
median_loan_amount = loans["LoanAmount"].median()

# Standard deviation
loan_amount_std = loans["LoanAmount"].std()

print("\n========== LOAN AMOUNT ANALYSIS ==========")

print(f"Total Loan Amount: ₹{total_loan_amount:,.2f}")

print(f"Average Loan Amount: ₹{average_loan_amount:,.2f}")

print(f"Median Loan Amount: ₹{median_loan_amount:,.2f}")

print(f"Loan Amount Standard Deviation: ₹{loan_amount_std:,.2f}")








# STEP 4: MINIMUM & MAXIMUM LOAN AMOUNT

# Minimum loan amount
minimum_loan_amount = loans["LoanAmount"].min()

# Maximum loan amount
maximum_loan_amount = loans["LoanAmount"].max()

# Record of minimum loan
minimum_loan_record = loans.loc[
    loans["LoanAmount"].idxmin()
]

# Record of maximum loan
maximum_loan_record = loans.loc[
    loans["LoanAmount"].idxmax()
]

print("\n========== MINIMUM & MAXIMUM LOAN ANALYSIS ==========")

print(f"Minimum Loan Amount: ₹{minimum_loan_amount:,.2f}")

print(f"Maximum Loan Amount: ₹{maximum_loan_amount:,.2f}")

print("\nMinimum Loan Details:")
print(minimum_loan_record)

print("\nMaximum Loan Details:")
print(maximum_loan_record)






# STEP 5: LOAN TYPE DISTRIBUTION

# Count loans by loan type
loan_type_counts = loans["LoanType"].value_counts()

# Calculate percentage distribution
loan_type_percentage = (
    loans["LoanType"].value_counts(normalize=True) * 100
)

# Combine counts and percentages
loan_type_summary = pd.DataFrame({
    "TotalLoans": loan_type_counts,
    "Percentage": loan_type_percentage
})

print("\n========== LOAN TYPE DISTRIBUTION ==========")

print("\nLoan Type Counts:")
print(loan_type_counts)

print("\nLoan Type Percentages:")
print(loan_type_percentage.round(2))

print("\nLoan Type Summary:")
print(loan_type_summary.round(2))

# Most common loan type
most_common_loan_type = loan_type_counts.idxmax()

print(f"\nMost Common Loan Type: {most_common_loan_type}")






# STEP 6: LOAN STATUS DISTRIBUTION

# Count loans by status
loan_status_counts = loans["LoanStatus"].value_counts()

# Calculate status percentages
loan_status_percentage = (
    loans["LoanStatus"].value_counts(normalize=True) * 100
)

# Combine counts and percentages
loan_status_summary = pd.DataFrame({
    "TotalLoans": loan_status_counts,
    "Percentage": loan_status_percentage
})

print("\n========== LOAN STATUS DISTRIBUTION ==========")

print("\nLoan Status Counts:")
print(loan_status_counts)

print("\nLoan Status Percentages:")
print(loan_status_percentage.round(2))

print("\nLoan Status Summary:")
print(loan_status_summary.round(2))

# Most common loan status
most_common_loan_status = loan_status_counts.idxmax()

print(f"\nMost Common Loan Status: {most_common_loan_status}")








# STEP 7: LOAN INTEREST RATE ANALYSIS

# Average interest rate
average_interest_rate = loans["InterestRate"].mean()

# Median interest rate
median_interest_rate = loans["InterestRate"].median()

# Minimum interest rate
minimum_interest_rate = loans["InterestRate"].min()

# Maximum interest rate
maximum_interest_rate = loans["InterestRate"].max()

# Standard deviation of interest rate
interest_rate_std = loans["InterestRate"].std()

print("\n========== LOAN INTEREST RATE ANALYSIS ==========")

print(f"Average Interest Rate: {average_interest_rate:.2f}%")

print(f"Median Interest Rate: {median_interest_rate:.2f}%")

print(f"Minimum Interest Rate: {minimum_interest_rate:.2f}%")

print(f"Maximum Interest Rate: {maximum_interest_rate:.2f}%")

print(f"Interest Rate Standard Deviation: {interest_rate_std:.2f}%")










# STEP 8: LOAN TENURE ANALYSIS

# Average loan tenure
average_tenure = loans["TenureMonths"].mean()

# Median loan tenure
median_tenure = loans["TenureMonths"].median()

# Minimum loan tenure
minimum_tenure = loans["TenureMonths"].min()

# Maximum loan tenure
maximum_tenure = loans["TenureMonths"].max()

# Most common loan tenure
most_common_tenure = loans["TenureMonths"].mode()[0]

# Count loans by tenure
tenure_distribution = loans["TenureMonths"].value_counts().sort_index()

print("\n========== LOAN TENURE ANALYSIS ==========")

print(f"Average Loan Tenure: {average_tenure:.2f} months")

print(f"Median Loan Tenure: {median_tenure:.2f} months")

print(f"Minimum Loan Tenure: {minimum_tenure} months")

print(f"Maximum Loan Tenure: {maximum_tenure} months")

print(f"Most Common Loan Tenure: {most_common_tenure} months")

print("\nLoan Tenure Distribution:")
print(tenure_distribution)









# STEP 9: EMI AMOUNT ANALYSIS

# Total EMI amount
total_emi_amount = loans["EMIAmount"].sum()

# Average EMI amount
average_emi_amount = loans["EMIAmount"].mean()

# Median EMI amount
median_emi_amount = loans["EMIAmount"].median()

# Minimum EMI amount
minimum_emi_amount = loans["EMIAmount"].min()

# Maximum EMI amount
maximum_emi_amount = loans["EMIAmount"].max()

# Standard deviation of EMI
emi_std = loans["EMIAmount"].std()

print("\n========== EMI AMOUNT ANALYSIS ==========")

print(f"Total EMI Amount: ₹{total_emi_amount:,.2f}")

print(f"Average EMI Amount: ₹{average_emi_amount:,.2f}")

print(f"Median EMI Amount: ₹{median_emi_amount:,.2f}")

print(f"Minimum EMI Amount: ₹{minimum_emi_amount:,.2f}")

print(f"Maximum EMI Amount: ₹{maximum_emi_amount:,.2f}")

print(f"EMI Standard Deviation: ₹{emi_std:,.2f}")












# STEP 10: LOAN AMOUNT BY LOAN TYPE ANALYSIS

# Group loans by LoanType and calculate loan statistics
loan_type_analysis = loans.groupby("LoanType")["LoanAmount"].agg(
    Total_Loans="count",
    Total_Loan_Amount="sum",
    Average_Loan_Amount="mean",
    Median_Loan_Amount="median"
)

# Sort loan types by total loan amount in descending order
loan_type_analysis = loan_type_analysis.sort_values(
    by="Total_Loan_Amount",
    ascending=False
)

# Display results
print("\n========== LOAN AMOUNT BY LOAN TYPE ==========")

print(loan_type_analysis)

# Find loan type contributing the highest total loan amount
highest_loan_type = loan_type_analysis["Total_Loan_Amount"].idxmax()

# Find the highest total loan amount
highest_loan_amount = loan_type_analysis["Total_Loan_Amount"].max()

print(f"\nLoan Type with Highest Total Amount: {highest_loan_type}")

print(f"Highest Total Loan Amount: ₹{highest_loan_amount:,.2f}")












# STEP 11: LOAN AMOUNT BY LOAN STATUS ANALYSIS

# Group loans by LoanStatus and calculate loan statistics
loan_status_analysis = loans.groupby("LoanStatus")["LoanAmount"].agg(
    Total_Loans="count",
    Total_Loan_Amount="sum",
    Average_Loan_Amount="mean",
    Median_Loan_Amount="median"
)

# Sort by total loan amount in descending order
loan_status_analysis = loan_status_analysis.sort_values(
    by="Total_Loan_Amount",
    ascending=False
)

# Display analysis
print("\n========== LOAN AMOUNT BY LOAN STATUS ==========")

print(loan_status_analysis)

# Find status with the highest total loan amount
highest_status_amount = loan_status_analysis["Total_Loan_Amount"].idxmax()

# Find the highest total amount
highest_status_total = loan_status_analysis["Total_Loan_Amount"].max()

# Find status with the highest number of loans
highest_status_count = loan_status_analysis["Total_Loans"].idxmax()

print(f"\nStatus with Highest Total Loan Amount: {highest_status_amount}")

print(f"Highest Total Loan Amount: ₹{highest_status_total:,.2f}")

print(f"Status with Highest Number of Loans: {highest_status_count}")










# STEP 12: BRANCH-WISE LOAN ANALYSIS

# Load branch dataset
branches = pd.read_csv(DATA_DIR / "branches.csv")

# Merge loans with branch details
loan_branch = loans.merge(
    branches[["BranchID", "BranchName", "City", "State", "Region"]],
    on="BranchID",
    how="left"
)

# Group loans by branch and calculate statistics
branch_loan_analysis = loan_branch.groupby(
    ["BranchID", "BranchName", "City", "State", "Region"]
).agg(
    Total_Loans=("LoanID", "count"),
    Total_Loan_Amount=("LoanAmount", "sum"),
    Average_Loan_Amount=("LoanAmount", "mean")
)

# Sort branches by total loan amount
branch_loan_analysis = branch_loan_analysis.sort_values(
    by="Total_Loan_Amount",
    ascending=False
)

# Display top 10 branches
print("\n========== BRANCH-WISE LOAN ANALYSIS ==========")

print(branch_loan_analysis.head(10))

# Identify branch with highest total loan amount
highest_loan_branch = branch_loan_analysis["Total_Loan_Amount"].idxmax()

print("\nBranch with Highest Loan Amount:")
print(f"Branch ID: {highest_loan_branch[0]}")
print(f"Branch Name: {highest_loan_branch[1]}")
print(f"City: {highest_loan_branch[2]}")
print(f"State: {highest_loan_branch[3]}")
print(f"Region: {highest_loan_branch[4]}")

print(
    f"Total Loan Amount: ₹"
    f"{branch_loan_analysis['Total_Loan_Amount'].max():,.2f}"
)

# Identify branch with highest number of loans
highest_loan_count_branch = branch_loan_analysis["Total_Loans"].idxmax()

print("\nBranch with Highest Number of Loans:")
print(f"Branch ID: {highest_loan_count_branch[0]}")
print(f"Branch Name: {highest_loan_count_branch[1]}")
print(
    f"Total Loans: "
    f"{branch_loan_analysis['Total_Loans'].max():,}"
)











# STEP 13: LOAN APPLICATIONS BY YEAR ANALYSIS

# Convert ApplicationDate into datetime format
loans["ApplicationDate"] = pd.to_datetime(
    loans["ApplicationDate"]
)

# Extract year from ApplicationDate
loans["ApplicationYear"] = loans["ApplicationDate"].dt.year

# Group loans by application year
yearly_loan_analysis = loans.groupby("ApplicationYear").agg(
    Total_Loans=("LoanID", "count"),
    Total_Loan_Amount=("LoanAmount", "sum"),
    Average_Loan_Amount=("LoanAmount", "mean")
)

# Display yearly analysis
print("\n========== LOAN APPLICATIONS BY YEAR ==========")

print(yearly_loan_analysis)

# Find year with highest number of loans
highest_loan_year = yearly_loan_analysis["Total_Loans"].idxmax()

# Find year with highest total loan amount
highest_amount_year = yearly_loan_analysis[
    "Total_Loan_Amount"
].idxmax()

print(f"\nYear with Highest Loan Applications: {highest_loan_year}")

print(
    f"Highest Number of Loans: "
    f"{yearly_loan_analysis['Total_Loans'].max():,}"
)

print(f"\nYear with Highest Loan Amount: {highest_amount_year}")

print(
    f"Highest Total Loan Amount: ₹"
    f"{yearly_loan_analysis['Total_Loan_Amount'].max():,.2f}"
)







# STEP 14: LOAN AMOUNT BY INTEREST RATE ANALYSIS

# Create interest rate categories
loans["InterestCategory"] = pd.cut(
    loans["InterestRate"],
    bins=[0, 10, 14, float("inf")],
    labels=["Low Interest", "Medium Interest", "High Interest"],
    right=False
)

# Group loans by interest category
interest_analysis = loans.groupby(
    "InterestCategory",
    observed=False
).agg(
    Total_Loans=("LoanID", "count"),
    Total_Loan_Amount=("LoanAmount", "sum"),
    Average_Loan_Amount=("LoanAmount", "mean"),
    Average_Interest_Rate=("InterestRate", "mean")
)

# Display results
print("\n========== LOAN AMOUNT BY INTEREST RATE ==========")

print(interest_analysis)

# Find category with highest number of loans
highest_interest_loan_count = interest_analysis[
    "Total_Loans"
].idxmax()

# Find category with highest total loan amount
highest_interest_loan_amount = interest_analysis[
    "Total_Loan_Amount"
].idxmax()

print(
    f"\nInterest Category with Highest Number of Loans: "
    f"{highest_interest_loan_count}"
)

print(
    f"Highest Loan Count: "
    f"{interest_analysis['Total_Loans'].max():,}"
)

print(
    f"\nInterest Category with Highest Loan Amount: "
    f"{highest_interest_loan_amount}"
)

print(
    f"Highest Total Loan Amount: ₹"
    f"{interest_analysis['Total_Loan_Amount'].max():,.2f}"
)







# STEP 15: LOAN AMOUNT BY TENURE ANALYSIS

# Create tenure categories in years
loans["TenureYears"] = loans["TenureMonths"] / 12

# Group loans by tenure
tenure_analysis = loans.groupby("TenureMonths").agg(
    Total_Loans=("LoanID", "count"),
    Total_Loan_Amount=("LoanAmount", "sum"),
    Average_Loan_Amount=("LoanAmount", "mean"),
    Average_EMI=("EMIAmount", "mean")
)

# Sort by tenure
tenure_analysis = tenure_analysis.sort_index()

# Display results
print("\n========== LOAN AMOUNT BY TENURE ==========")

print(tenure_analysis)

# Identify tenure with highest number of loans
highest_loan_tenure = tenure_analysis["Total_Loans"].idxmax()

# Identify tenure with highest total loan amount
highest_amount_tenure = tenure_analysis[
    "Total_Loan_Amount"
].idxmax()

print(
    f"\nTenure with Highest Number of Loans: "
    f"{highest_loan_tenure} months "
    f"({highest_loan_tenure / 12:.1f} years)"
)

print(
    f"Highest Number of Loans: "
    f"{tenure_analysis['Total_Loans'].max():,}"
)

print(
    f"\nTenure with Highest Total Loan Amount: "
    f"{highest_amount_tenure} months "
    f"({highest_amount_tenure / 12:.1f} years)"
)

print(
    f"Highest Total Loan Amount: ₹"
    f"{tenure_analysis['Total_Loan_Amount'].max():,.2f}"
)











# STEP 16: CUSTOMER-WISE LOAN ANALYSIS

# Group loans by customer
customer_loan_analysis = loans.groupby("CustomerID").agg(
    Total_Loans=("LoanID", "count"),
    Total_Loan_Amount=("LoanAmount", "sum"),
    Average_Loan_Amount=("LoanAmount", "mean")
)

# Sort customers by total loan amount
customer_loan_analysis = customer_loan_analysis.sort_values(
    by="Total_Loan_Amount",
    ascending=False
)

# Display top 10 customers
print("\n========== TOP 10 CUSTOMERS BY LOAN AMOUNT ==========")

print(customer_loan_analysis.head(10))

# Identify customer with highest total loan amount
highest_loan_customer = customer_loan_analysis[
    "Total_Loan_Amount"
].idxmax()

print("\nCustomer with Highest Total Loan Amount:")
print(f"Customer ID: {highest_loan_customer}")

print(
    f"Total Loan Amount: ₹"
    f"{customer_loan_analysis['Total_Loan_Amount'].max():,.2f}"
)

# Identify customer with highest number of loans
highest_loan_count_customer = customer_loan_analysis[
    "Total_Loans"
].idxmax()

print("\nCustomer with Highest Number of Loans:")
print(f"Customer ID: {highest_loan_count_customer}")

print(
    f"Total Loans: "
    f"{customer_loan_analysis['Total_Loans'].max():,}"
)

# Calculate customers with multiple loans
multiple_loan_customers = (
    customer_loan_analysis["Total_Loans"] > 1
).sum()

print(
    f"\nCustomers with Multiple Loans: "
    f"{multiple_loan_customers:,}"
)









# STEP 17: LOAN TYPE VS LOAN STATUS ANALYSIS

# Create cross-tabulation between LoanType and LoanStatus
loan_type_status = pd.crosstab(
    loans["LoanType"],
    loans["LoanStatus"]
)

# Display loan type vs loan status
print("\n========== LOAN TYPE VS LOAN STATUS ==========")

print(loan_type_status)

# Calculate total loans by loan type
loan_type_status["Total"] = loan_type_status.sum(axis=1)

# Calculate total loans by status
loan_type_status.loc["Total"] = loan_type_status.sum(axis=0)

# Display cross-tabulation with totals
print("\n========== LOAN TYPE VS LOAN STATUS WITH TOTALS ==========")

print(loan_type_status)

# Find loan type with highest rejected loans
highest_rejected_loan_type = loan_type_status.loc[
    loan_type_status.index != "Total", "Rejected"
].idxmax()

print(
    f"\nLoan Type with Highest Rejected Loans: "
    f"{highest_rejected_loan_type}"
)

print(
    f"Rejected Loans: "
    f"{loan_type_status.loc[highest_rejected_loan_type, 'Rejected']:,}"
)

# Find loan type with highest active loans
highest_active_loan_type = loan_type_status.loc[
    loan_type_status.index != "Total", "Active"
].idxmax()

print(
    f"\nLoan Type with Highest Active Loans: "
    f"{highest_active_loan_type}"
)

print(
    f"Active Loans: "
    f"{loan_type_status.loc[highest_active_loan_type, 'Active']:,}"
)











# STEP 18: FINAL LOAN BUSINESS INSIGHTS

# Calculate overall loan metrics
total_loans = loans["LoanID"].nunique()
unique_customers = loans["CustomerID"].nunique()

total_loan_amount = loans["LoanAmount"].sum()
average_loan_amount = loans["LoanAmount"].mean()
median_loan_amount = loans["LoanAmount"].median()

average_interest_rate = loans["InterestRate"].mean()
average_tenure = loans["TenureMonths"].mean()
average_emi = loans["EMIAmount"].mean()

# Find most common loan type and status
most_common_loan_type = loans["LoanType"].mode()[0]
most_common_loan_status = loans["LoanStatus"].mode()[0]

# Find customer with highest total loan amount
customer_loan_summary = loans.groupby("CustomerID").agg(
    Total_Loans=("LoanID", "count"),
    Total_Loan_Amount=("LoanAmount", "sum")
)

top_customer = customer_loan_summary["Total_Loan_Amount"].idxmax()
top_customer_amount = customer_loan_summary.loc[
    top_customer, "Total_Loan_Amount"
]

# Find branch with highest total loan amount
branch_loan_summary = loans.groupby("BranchID").agg(
    Total_Loans=("LoanID", "count"),
    Total_Loan_Amount=("LoanAmount", "sum")
)

top_branch = branch_loan_summary["Total_Loan_Amount"].idxmax()
top_branch_amount = branch_loan_summary.loc[
    top_branch, "Total_Loan_Amount"
]

# Calculate rejected loan percentage
rejected_loans = (loans["LoanStatus"] == "Rejected").sum()

rejection_rate = (rejected_loans / total_loans) * 100

# Find year with highest loan applications
loans["ApplicationYear"] = pd.to_datetime(
    loans["ApplicationDate"]
).dt.year

yearly_loan_counts = loans["ApplicationYear"].value_counts()

highest_application_year = yearly_loan_counts.idxmax()
highest_application_count = yearly_loan_counts.max()

# Display final business insights
print("\n========== FINAL LOAN BUSINESS INSIGHTS ==========")

print(f"Total Loans: {total_loans:,}")
print(f"Unique Customers: {unique_customers:,}")

print(f"Total Loan Amount: ₹{total_loan_amount:,.2f}")
print(f"Average Loan Amount: ₹{average_loan_amount:,.2f}")
print(f"Median Loan Amount: ₹{median_loan_amount:,.2f}")

print(f"Average Interest Rate: {average_interest_rate:.2f}%")
print(f"Average Loan Tenure: {average_tenure:.2f} months")
print(f"Average EMI Amount: ₹{average_emi:,.2f}")

print(f"Most Common Loan Type: {most_common_loan_type}")
print(f"Most Common Loan Status: {most_common_loan_status}")

print(f"Customer with Highest Total Loan Amount: {top_customer}")
print(f"Highest Customer Loan Amount: ₹{top_customer_amount:,.2f}")

print(f"Branch with Highest Total Loan Amount: {top_branch}")
print(f"Highest Branch Loan Amount: ₹{top_branch_amount:,.2f}")

print(f"Total Rejected Loans: {rejected_loans:,}")
print(f"Overall Loan Rejection Rate: {rejection_rate:.2f}%")

print(f"Year with Highest Loan Applications: {highest_application_year}")
print(f"Highest Number of Loan Applications: {highest_application_count:,}")
