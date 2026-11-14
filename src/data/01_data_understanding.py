
from pathlib import Path

# Get the project root directory
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Define the raw dataset directory
DATASET_DIR = PROJECT_DIR / "dataset" / "raw"

print("Project Directory:", PROJECT_DIR)
print("Dataset Directory:", DATASET_DIR)

# Check whether dataset files exist
files = [
    "branches.csv",
    "customers.csv",
    "accounts.csv",
    "transactions.csv",
    "loans.csv",
    "cards.csv"
]

for file in files:
    file_path = DATASET_DIR / file
    print(file, ":", file_path.exists())





import pandas as pd

# Load all datasets
branches = pd.read_csv(DATASET_DIR / "branches.csv")
customers = pd.read_csv(DATASET_DIR / "customers.csv")
accounts = pd.read_csv(DATASET_DIR / "accounts.csv")
transactions = pd.read_csv(DATASET_DIR / "transactions.csv")
loans = pd.read_csv(DATASET_DIR / "loans.csv")
cards = pd.read_csv(DATASET_DIR / "cards.csv")

# Store datasets in a dictionary
datasets = {
    "Branches": branches,
    "Customers": customers,
    "Accounts": accounts,
    "Transactions": transactions,
    "Loans": loans,
    "Cards": cards
}

# Display dataset dimensions
for name, df in datasets.items():
    print(f"\n{name} Dataset")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])





# Display column names of all datasets

for name, df in datasets.items():
    print(f"\n{name} Columns:")
    print(df.columns.tolist())





# Check data types of all datasets

for name, df in datasets.items():
    print(f"\n{name} Data Types:")
    print(df.dtypes)





# Check missing values in all datasets

for name, df in datasets.items():
    print(f"\n{name} Missing Values:")
    print(df.isnull().sum())
    
    print("Total Missing Values:", df.isnull().sum().sum())




# Check duplicate rows in all datasets

for name, df in datasets.items():
    print(f"\n{name} Duplicate Rows:")
    print("Duplicate Count:", df.duplicated().sum())





# Check primary key uniqueness

primary_keys = {
    "Branches": "BranchID",
    "Customers": "CustomerID",
    "Accounts": "AccountID",
    "Transactions": "TransactionID",
    "Loans": "LoanID",
    "Cards": "CardID"
}

for name, column in primary_keys.items():
    df = datasets[name]

    print(f"\n{name} Primary Key Check:")
    print("Duplicate IDs:", df[column].duplicated().sum())
    print("Unique IDs:", df[column].nunique())
    print("Total Records:", len(df))





# Convert date columns into datetime format

date_columns = {
    "Branches": "OpenedDate",
    "Customers": "JoinDate",
    "Accounts": "OpeningDate",
    "Transactions": "TransactionDate",
    "Loans": "ApplicationDate",
    "Cards": "IssueDate"
}

for name, column in date_columns.items():
    datasets[name][column] = pd.to_datetime(
        datasets[name][column],
        errors="coerce"
    )

    print(f"\n{name} - {column}:")
    print("Data Type:", datasets[name][column].dtype)
    print("Invalid Dates:", datasets[name][column].isna().sum())




# Check date range in all datasets

for name, column in date_columns.items():
    df = datasets[name]

    print(f"\n{name} Date Range:")
    print("Minimum Date:", df[column].min())
    print("Maximum Date:", df[column].max())





# Check unique values in categorical columns

categorical_columns = {
    "Branches": ["City", "State", "Region", "BranchType"],
    "Customers": ["Gender", "City", "State", "CustomerSegment"],
    "Accounts": ["AccountType", "AccountStatus", "Currency"],
    "Transactions": ["TransactionType", "TransactionStatus", "Channel"],
    "Loans": ["LoanType", "LoanStatus"],
    "Cards": ["CardType", "CardStatus"]
}

for name, columns in categorical_columns.items():
    df = datasets[name]

    print(f"\n{name} Categorical Values:")

    for column in columns:
        print(f"\n{column}:")
        print(df[column].unique())





# Statistical summary of numerical columns only

for name, df in datasets.items():

    numeric_df = df.select_dtypes(include="number")

    print(f"\n{name} Numerical Summary:")

    if numeric_df.empty:
        print("No numerical columns available.")
    else:
        print(numeric_df.describe())






# Outlier analysis using IQR method

outlier_columns = {
    "Customers": ["Age"],
    "Accounts": ["CurrentBalance"],
    "Transactions": ["Amount"],
    "Loans": ["LoanAmount", "InterestRate", "TenureMonths", "EMIAmount"],
    "Cards": ["CreditLimit"]
}

for name, columns in outlier_columns.items():

    df = datasets[name]

    print(f"\n{name} Outlier Analysis:")

    for column in columns:

        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)

        IQR = Q3 - Q1

        lower_limit = Q1 - 1.5 * IQR
        upper_limit = Q3 + 1.5 * IQR

        outliers = df[
            (df[column] < lower_limit) |
            (df[column] > upper_limit)
        ]

        print(f"\nColumn: {column}")
        print("Lower Limit:", lower_limit)
        print("Upper Limit:", upper_limit)
        print("Outlier Count:", len(outliers))








# Inspect transaction outlier records

Q1 = transactions["Amount"].quantile(0.25)
Q3 = transactions["Amount"].quantile(0.75)

IQR = Q3 - Q1

upper_limit = Q3 + (1.5 * IQR)

transaction_outliers = transactions[
    transactions["Amount"] > upper_limit
]

print("Total Transaction Outliers:", len(transaction_outliers))

print("\nTop 10 Highest Transaction Outliers:")

top_10_outliers = transaction_outliers[
    [
        "TransactionID",
        "AccountID",
        "TransactionDate",
        "TransactionType",
        "Amount",
        "TransactionStatus"
    ]
].sort_values(by="Amount", ascending=False).head(10)

print(top_10_outliers)




# Validate Transactions to Accounts relationship

invalid_accounts = transactions[
    ~transactions["AccountID"].isin(accounts["AccountID"])
]

print("\nTransactions - Accounts Foreign Key Check:")
print("Invalid Account IDs:", len(invalid_accounts))







# Validate Accounts to Customers relationship

invalid_customers = accounts[
    ~accounts["CustomerID"].isin(customers["CustomerID"])
]

print("\nAccounts - Customers Foreign Key Check:")
print("Invalid Customer IDs:", len(invalid_customers))






# Validate Accounts to Branches relationship

invalid_branches = accounts[
    ~accounts["BranchID"].isin(branches["BranchID"])
]

print("\nAccounts - Branches Foreign Key Check:")
print("Invalid Branch IDs:", len(invalid_branches))






# Validate Loans to Customers relationship

invalid_loan_customers = loans[
    ~loans["CustomerID"].isin(customers["CustomerID"])
]

print("\nLoans - Customers Foreign Key Check:")
print("Invalid Customer IDs:", len(invalid_loan_customers))




# Validate Loans to Accounts relationship

invalid_loan_accounts = loans[
    ~loans["AccountID"].isin(accounts["AccountID"])
]

print("\nLoans - Accounts Foreign Key Check:")
print("Invalid Account IDs:", len(invalid_loan_accounts))





# Validate Loans to Branches relationship

invalid_loan_branches = loans[
    ~loans["BranchID"].isin(branches["BranchID"])
]

print("\nLoans - Branches Foreign Key Check:")
print("Invalid Branch IDs:", len(invalid_loan_branches))




# Validate Cards to Customers relationship

invalid_card_customers = cards[
    ~cards["CustomerID"].isin(customers["CustomerID"])
]

print("\nCards - Customers Foreign Key Check:")
print("Invalid Customer IDs:", len(invalid_card_customers))






# Validate Cards to Accounts relationship

invalid_card_accounts = cards[
    ~cards["AccountID"].isin(accounts["AccountID"])
]

print("\nCards - Accounts Foreign Key Check:")
print("Invalid Account IDs:", len(invalid_card_accounts))




# Validate Customer Age

invalid_age = customers[
    (customers["Age"] < 18) |
    (customers["Age"] > 100)
]

print("\nCustomer Age Validation:")
print("Invalid Age Records:", len(invalid_age))



# Check Negative Account Balances

negative_balances = accounts[
    accounts["CurrentBalance"] < 0
]

print("\nAccount Balance Validation:")
print("Negative Balance Records:", len(negative_balances))





# Validate Transaction Amount

invalid_transactions = transactions[
    transactions["Amount"] <= 0
]

print("\nTransaction Amount Validation:")
print("Invalid Transaction Amounts:", len(invalid_transactions))





# Validate Loan Amount

invalid_loans = loans[
    loans["LoanAmount"] <= 0
]

print("\nLoan Amount Validation:")
print("Invalid Loan Amounts:", len(invalid_loans))




# Validate Loan Interest Rate

invalid_interest_rates = loans[
    (loans["InterestRate"] < 7) |
    (loans["InterestRate"] > 18)
]

print("\nInterest Rate Validation:")
print("Invalid Interest Rates:", len(invalid_interest_rates))







# Validate Loan Tenure

invalid_tenure = loans[
    (loans["TenureMonths"] < 12) |
    (loans["TenureMonths"] > 240)
]

print("\nLoan Tenure Validation:")
print("Invalid Loan Tenure Records:", len(invalid_tenure))






# Validate Loan EMI

invalid_emi = loans[
    loans["EMIAmount"] <= 0
]

print("\nLoan EMI Validation:")
print("Invalid EMI Records:", len(invalid_emi))






# Validate Card Credit Limit

invalid_credit_limits = cards[
    cards["CreditLimit"] < 0
]

print("\nCard Credit Limit Validation:")
print("Invalid Credit Limit Records:", len(invalid_credit_limits))




# Validate Transaction Status

valid_statuses = ["Successful", "Failed", "Reversed"]

invalid_statuses = transactions[
    ~transactions["TransactionStatus"].isin(valid_statuses)
]

print("\nTransaction Status Validation:")
print("Invalid Transaction Status Records:", len(invalid_statuses))




# Final Data Quality Summary

print("\n========== FINAL DATA QUALITY SUMMARY ==========")

for name, df in datasets.items():

    print(f"\n{name} Dataset")
    print("--------------------------------")

    print("Total Records:", len(df))
    print("Total Columns:", len(df.columns))
    print("Missing Values:", df.isnull().sum().sum())
    print("Duplicate Rows:", df.duplicated().sum())