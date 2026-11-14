
# STEP 1: CARDS DATASET OVERVIEW
import os
import pandas as pd
from pathlib import Path


# Get Banking-Financial-Analytics project directory
PROJECT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

# Get processed dataset directory
PROCESSED_DATA_DIR = os.path.join(
    PROJECT_DIR,
    "dataset",
    "processed"
)


# Define project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Define processed dataset directory
DATA_DIR = BASE_DIR / "dataset" / "processed"

# Load cards dataset
cards = pd.read_csv(DATA_DIR / "cards.csv")

# Display dataset shape
print("\n========== CARDS DATASET SHAPE ==========")
print(cards.shape)

# Display first 5 records
print("\n========== FIRST 5 RECORDS ==========")
print(cards.head())

# Display column names
print("\n========== COLUMN NAMES ==========")
print(cards.columns.tolist())

# Display dataset information
print("\n========== DATASET INFORMATION ==========")
cards.info()

# Display missing values
print("\n========== MISSING VALUES ==========")
print(cards.isnull().sum())

# Display duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print(cards.duplicated().sum())

# Display unique values in each column
print("\n========== UNIQUE VALUES ==========")
print(cards.nunique())







# STEP 2: TOTAL CARDS ANALYSIS

# Calculate total cards
total_cards = len(cards)

# Calculate unique card IDs
unique_cards = cards["CardID"].nunique()

# Calculate unique customers
unique_customers = cards["CustomerID"].nunique()

# Calculate unique accounts
unique_accounts = cards["AccountID"].nunique()

# Count cards held by each customer
cards_per_customer = cards.groupby("CustomerID")["CardID"].count()

# Find customers having multiple cards
multiple_card_customers = (cards_per_customer > 1).sum()

# Find maximum cards held by a single customer
max_cards_per_customer = cards_per_customer.max()

# Display results
print("\n========== TOTAL CARDS ANALYSIS ==========")

print(f"Total Cards: {total_cards:,}")
print(f"Unique Card IDs: {unique_cards:,}")
print(f"Unique Customers: {unique_customers:,}")
print(f"Unique Accounts: {unique_accounts:,}")

print(
    f"Customers with Multiple Cards: "
    f"{multiple_card_customers:,}"
)

print(
    f"Maximum Cards Held by a Single Customer: "
    f"{max_cards_per_customer:,}"
)








# STEP 3: CARD TYPE ANALYSIS

# Count cards by card type
card_type_counts = cards["CardType"].value_counts()

# Calculate percentage distribution
card_type_percentage = (
    cards["CardType"].value_counts(normalize=True) * 100
)

# Combine counts and percentages
card_type_analysis = pd.DataFrame({
    "Total_Cards": card_type_counts,
    "Percentage": card_type_percentage
})

# Display card type analysis
print("\n========== CARD TYPE ANALYSIS ==========")

print(card_type_analysis)

# Find most common card type
most_common_card_type = card_type_counts.idxmax()

# Find highest card count
highest_card_count = card_type_counts.max()

# Display most common card type
print(
    f"\nMost Common Card Type: "
    f"{most_common_card_type}"
)

print(
    f"Highest Card Count: "
    f"{highest_card_count:,}"
)









# STEP 4: CARD STATUS ANALYSIS

# Count cards by status
card_status_counts = cards["CardStatus"].value_counts()

# Calculate percentage distribution
card_status_percentage = (
    cards["CardStatus"].value_counts(normalize=True) * 100
)

# Combine counts and percentages
card_status_analysis = pd.DataFrame({
    "Total_Cards": card_status_counts,
    "Percentage": card_status_percentage
})

# Display card status analysis
print("\n========== CARD STATUS ANALYSIS ==========")

print(card_status_analysis)

# Find most common card status
most_common_card_status = card_status_counts.idxmax()

# Find status with the highest number of cards
highest_status_count = card_status_counts.max()

# Find status with the lowest number of cards
lowest_status = card_status_counts.idxmin()

# Display insights
print(
    f"\nMost Common Card Status: "
    f"{most_common_card_status}"
)

print(
    f"Highest Status Count: "
    f"{highest_status_count:,}"
)

print(
    f"Status with Lowest Card Count: "
    f"{lowest_status}"
)

print(
    f"Lowest Status Count: "
    f"{card_status_counts.min():,}"
)










# STEP 5: CREDIT LIMIT ANALYSIS

# Calculate total credit limit
total_credit_limit = cards["CreditLimit"].sum()

# Calculate average credit limit
average_credit_limit = cards["CreditLimit"].mean()

# Calculate median credit limit
median_credit_limit = cards["CreditLimit"].median()

# Calculate minimum credit limit
minimum_credit_limit = cards["CreditLimit"].min()

# Calculate maximum credit limit
maximum_credit_limit = cards["CreditLimit"].max()

# Calculate standard deviation
credit_limit_std = cards["CreditLimit"].std()

# Display credit limit analysis
print("\n========== CREDIT LIMIT ANALYSIS ==========")

print(f"Total Credit Limit: ₹{total_credit_limit:,.2f}")
print(f"Average Credit Limit: ₹{average_credit_limit:,.2f}")
print(f"Median Credit Limit: ₹{median_credit_limit:,.2f}")
print(f"Minimum Credit Limit: ₹{minimum_credit_limit:,.2f}")
print(f"Maximum Credit Limit: ₹{maximum_credit_limit:,.2f}")
print(f"Credit Limit Standard Deviation: ₹{credit_limit_std:,.2f}")










# STEP 6: CREDIT CARD LIMIT ANALYSIS

# Filter only Credit cards
credit_cards = cards[cards["CardType"] == "Credit"]

# Calculate total Credit cards
total_credit_cards = len(credit_cards)

# Calculate total Credit Limit
total_credit_limit = credit_cards["CreditLimit"].sum()

# Calculate average Credit Limit
average_credit_limit = credit_cards["CreditLimit"].mean()

# Calculate median Credit Limit
median_credit_limit = credit_cards["CreditLimit"].median()

# Calculate minimum Credit Limit
minimum_credit_limit = credit_cards["CreditLimit"].min()

# Calculate maximum Credit Limit
maximum_credit_limit = credit_cards["CreditLimit"].max()

# Calculate standard deviation
credit_limit_std = credit_cards["CreditLimit"].std()

# Display results
print("\n========== CREDIT CARD LIMIT ANALYSIS ==========")

print(f"Total Credit Cards: {total_credit_cards:,}")
print(f"Total Credit Limit: ₹{total_credit_limit:,.2f}")
print(f"Average Credit Limit: ₹{average_credit_limit:,.2f}")
print(f"Median Credit Limit: ₹{median_credit_limit:,.2f}")
print(f"Minimum Credit Limit: ₹{minimum_credit_limit:,.2f}")
print(f"Maximum Credit Limit: ₹{maximum_credit_limit:,.2f}")
print(f"Credit Limit Standard Deviation: ₹{credit_limit_std:,.2f}")












# STEP 7: ZERO CREDIT LIMIT ANALYSIS

# Count zero credit limits in all cards
zero_limit_cards = (cards["CreditLimit"] == 0).sum()

# Count zero credit limits in Credit cards
zero_limit_credit_cards = (
    credit_cards["CreditLimit"] == 0
).sum()

# Count zero credit limits in Debit cards
debit_cards = cards[cards["CardType"] == "Debit"]

zero_limit_debit_cards = (
    debit_cards["CreditLimit"] == 0
).sum()

# Calculate percentage of zero-limit Credit cards
zero_credit_percentage = (
    zero_limit_credit_cards / len(credit_cards)
) * 100

# Calculate percentage of zero-limit Debit cards
zero_debit_percentage = (
    zero_limit_debit_cards / len(debit_cards)
) * 100

# Display results
print("\n========== ZERO CREDIT LIMIT ANALYSIS ==========")

print(f"Total Zero Limit Cards: {zero_limit_cards:,}")

print(
    f"Zero Limit Credit Cards: "
    f"{zero_limit_credit_cards:,}"
)

print(
    f"Zero Limit Debit Cards: "
    f"{zero_limit_debit_cards:,}"
)

print(
    f"Zero Limit Credit Cards Percentage: "
    f"{zero_credit_percentage:.2f}%"
)

print(
    f"Zero Limit Debit Cards Percentage: "
    f"{zero_debit_percentage:.2f}%"
)









# STEP 8: CARD TYPE VS CARD STATUS ANALYSIS

# Create cross-tabulation
card_type_status = pd.crosstab(
    cards["CardType"],
    cards["CardStatus"]
)

# Display card type vs card status
print("\n========== CARD TYPE VS CARD STATUS ==========")

print(card_type_status)

# Add row totals
card_type_status["Total"] = card_type_status.sum(axis=1)

# Add column totals
card_type_status.loc["Total"] = card_type_status.sum(axis=0)

# Display cross-tabulation with totals
print("\n========== CARD TYPE VS CARD STATUS WITH TOTALS ==========")

print(card_type_status)

# Create cross-tabulation for zero credit limits
zero_limit_by_type = pd.crosstab(
    cards["CardType"],
    cards["CreditLimit"] == 0
)

# Rename columns
zero_limit_by_type.columns = [
    "Non_Zero_Limit",
    "Zero_Limit"
]

# Display zero credit limit distribution
print("\n========== ZERO CREDIT LIMIT BY CARD TYPE ==========")

print(zero_limit_by_type)








# STEP 9: ZERO CREDIT LIMIT VS CARD STATUS ANALYSIS

# Create a condition for zero credit limit cards
zero_limit_cards = cards[cards["CreditLimit"] == 0]

# Count zero limit cards by their status
zero_limit_status = zero_limit_cards["CardStatus"].value_counts()

# Display zero limit cards by status
print("\n========== ZERO CREDIT LIMIT VS CARD STATUS ==========")

print(zero_limit_status)

# Calculate percentage distribution
zero_limit_status_percentage = (
    zero_limit_cards["CardStatus"]
    .value_counts(normalize=True) * 100
)

# Display percentage distribution
print("\n========== ZERO CREDIT LIMIT STATUS PERCENTAGE ==========")

print(zero_limit_status_percentage.round(2))

# Create cross-tabulation of card type, status and zero limit
zero_limit_type_status = pd.crosstab(
    [zero_limit_cards["CardType"]],
    zero_limit_cards["CardStatus"]
)

# Display card type vs status for zero limit cards
print("\n========== ZERO LIMIT CARDS: TYPE VS STATUS ==========")

print(zero_limit_type_status)

# Calculate active zero limit cards
active_zero_limit_cards = zero_limit_cards[
    zero_limit_cards["CardStatus"] == "Active"
]

# Calculate non-active zero limit cards
non_active_zero_limit_cards = zero_limit_cards[
    zero_limit_cards["CardStatus"] != "Active"
]

# Display active and non-active zero limit counts
print("\n========== ZERO LIMIT ACTIVE VS NON-ACTIVE CARDS ==========")

print("Active Zero Limit Cards:", len(active_zero_limit_cards))

print("Non-Active Zero Limit Cards:", len(non_active_zero_limit_cards))










# STEP 10: CREDIT LIMIT ANALYSIS BY CARD TYPE

# Calculate credit limit statistics for each card type
card_type_limit_analysis = cards.groupby("CardType").agg(
    Total_Cards=("CardID", "count"),
    Total_Credit_Limit=("CreditLimit", "sum"),
    Average_Credit_Limit=("CreditLimit", "mean"),
    Median_Credit_Limit=("CreditLimit", "median"),
    Non_Zero_Limit_Cards=("CreditLimit", lambda x: (x > 0).sum())
)

# Display overall card type limit analysis
print("\n========== CREDIT LIMIT ANALYSIS BY CARD TYPE ==========")

print(card_type_limit_analysis.round(2))

# Filter cards having non-zero credit limits
non_zero_limit_cards = cards[cards["CreditLimit"] > 0]

# Calculate limit statistics after excluding zero values
non_zero_limit_analysis = non_zero_limit_cards.groupby("CardType").agg(
    Non_Zero_Cards=("CardID", "count"),
    Average_Non_Zero_Limit=("CreditLimit", "mean"),
    Median_Non_Zero_Limit=("CreditLimit", "median"),
    Minimum_Non_Zero_Limit=("CreditLimit", "min"),
    Maximum_Non_Zero_Limit=("CreditLimit", "max")
)

# Display non-zero limit analysis
print("\n========== NON-ZERO CREDIT LIMIT ANALYSIS BY CARD TYPE ==========")

print(non_zero_limit_analysis.round(2))

# Calculate percentage of non-zero limit cards by card type
non_zero_limit_percentage = (
    cards.groupby("CardType")["CreditLimit"]
    .apply(lambda x: (x > 0).mean() * 100)
)

# Display non-zero limit percentage
print("\n========== NON-ZERO LIMIT CARD PERCENTAGE ==========")

print(non_zero_limit_percentage.round(2))








# STEP 11: CREDIT LIMIT DISTRIBUTION ANALYSIS

# Create credit limit categories
cards["CreditLimitCategory"] = pd.cut(
    cards["CreditLimit"],
    bins=[-1, 0, 100000, 250000, 400000, float("inf")],
    labels=[
        "Zero Limit",
        "Low Limit",
        "Medium Limit",
        "High Limit",
        "Very High Limit"
    ]
)

# Count cards in each credit limit category
limit_category_counts = cards["CreditLimitCategory"].value_counts(
    sort=False
)

# Display category-wise card counts
print("\n========== CREDIT LIMIT CATEGORY DISTRIBUTION ==========")

print(limit_category_counts)

# Calculate percentage distribution
limit_category_percentage = (
    cards["CreditLimitCategory"]
    .value_counts(normalize=True, sort=False) * 100
)

# Display category-wise percentages
print("\n========== CREDIT LIMIT CATEGORY PERCENTAGE ==========")

print(limit_category_percentage.round(2))

# Create card type vs credit limit category cross-tabulation
card_type_limit_category = pd.crosstab(
    cards["CardType"],
    cards["CreditLimitCategory"]
)

# Display card type-wise category distribution
print("\n========== CARD TYPE VS CREDIT LIMIT CATEGORY ==========")

print(card_type_limit_category)

# Add row totals
card_type_limit_category["Total"] = (
    card_type_limit_category.sum(axis=1)
)

# Add column totals
card_type_limit_category.loc["Total"] = (
    card_type_limit_category.sum(axis=0)
)

# Display cross-tabulation with totals
print("\n========== CARD TYPE VS CREDIT LIMIT CATEGORY WITH TOTALS ==========")

print(card_type_limit_category)










# STEP 12: CARD ISSUANCE YEAR ANALYSIS

# Convert IssueDate into datetime format
cards["IssueDate"] = pd.to_datetime(cards["IssueDate"])

# Extract issuance year
cards["IssueYear"] = cards["IssueDate"].dt.year

# Count cards issued in each year
yearly_card_issuance = cards["IssueYear"].value_counts().sort_index()

# Display yearly card issuance
print("\n========== YEARLY CARD ISSUANCE ==========")

print(yearly_card_issuance)

# Calculate percentage distribution by year
yearly_issuance_percentage = (
    cards["IssueYear"].value_counts(normalize=True).sort_index() * 100
)

# Display yearly issuance percentage
print("\n========== YEARLY CARD ISSUANCE PERCENTAGE ==========")

print(yearly_issuance_percentage.round(2))

# Identify year with highest card issuance
highest_issuance_year = yearly_card_issuance.idxmax()

highest_issuance_count = yearly_card_issuance.max()

# Identify year with lowest card issuance
lowest_issuance_year = yearly_card_issuance.idxmin()

lowest_issuance_count = yearly_card_issuance.min()

# Display highest and lowest issuance years
print("\n========== HIGHEST AND LOWEST CARD ISSUANCE YEAR ==========")

print("Year with Highest Card Issuance:", highest_issuance_year)

print("Highest Card Issuance Count:", highest_issuance_count)

print("Year with Lowest Card Issuance:", lowest_issuance_year)

print("Lowest Card Issuance Count:", lowest_issuance_count)

# Analyse yearly issuance by card type
yearly_issuance_by_type = pd.crosstab(
    cards["IssueYear"],
    cards["CardType"]
)

# Add yearly totals
yearly_issuance_by_type["Total"] = yearly_issuance_by_type.sum(axis=1)

# Display yearly card type analysis
print("\n========== YEARLY CARD ISSUANCE BY CARD TYPE ==========")

print(yearly_issuance_by_type)









# STEP 13: MONTHLY CARD ISSUANCE ANALYSIS

# Extract month number from IssueDate
cards["IssueMonth"] = cards["IssueDate"].dt.month

# Extract month name from IssueDate
cards["IssueMonthName"] = cards["IssueDate"].dt.month_name()

# Count cards issued in each month
monthly_card_issuance = cards["IssueMonth"].value_counts().sort_index()

# Display monthly card issuance
print("\n========== MONTHLY CARD ISSUANCE ==========")

print(monthly_card_issuance)

# Create month number and month name mapping
month_names = (
    cards[["IssueMonth", "IssueMonthName"]]
    .drop_duplicates()
    .sort_values("IssueMonth")
    .set_index("IssueMonth")["IssueMonthName"]
)

# Display month-wise counts with month names
monthly_card_issuance.index = monthly_card_issuance.index.map(month_names)

print("\n========== MONTHLY CARD ISSUANCE WITH MONTH NAMES ==========")

print(monthly_card_issuance)

# Identify month with highest card issuance
highest_issuance_month = monthly_card_issuance.idxmax()

highest_issuance_count = monthly_card_issuance.max()

# Identify month with lowest card issuance
lowest_issuance_month = monthly_card_issuance.idxmin()

lowest_issuance_count = monthly_card_issuance.min()

# Display highest and lowest issuance months
print("\n========== HIGHEST AND LOWEST ISSUANCE MONTH ==========")

print("Month with Highest Card Issuance:", highest_issuance_month)

print("Highest Monthly Issuance Count:", highest_issuance_count)

print("Month with Lowest Card Issuance:", lowest_issuance_month)

print("Lowest Monthly Issuance Count:", lowest_issuance_count)

# Analyse monthly card issuance by card type
monthly_issuance_by_type = pd.crosstab(
    cards["IssueMonthName"],
    cards["CardType"]
)

# Arrange months in calendar order
monthly_issuance_by_type = monthly_issuance_by_type.reindex(
    month_names.values
)

# Add monthly totals
monthly_issuance_by_type["Total"] = monthly_issuance_by_type.sum(axis=1)

# Display monthly issuance by card type
print("\n========== MONTHLY CARD ISSUANCE BY CARD TYPE ==========")

print(monthly_issuance_by_type)









# STEP 14: CARD ISSUANCE BY CUSTOMER ANALYSIS

# Group cards by CustomerID and count cards held by each customer
customer_card_counts = cards.groupby("CustomerID").agg(
    Total_Cards=("CardID", "count")
)

# Display first few customer card counts
print("\n========== CUSTOMER-WISE CARD COUNTS ==========")

print(customer_card_counts.head())

# Count customers according to number of cards they hold
customer_card_distribution = (
    customer_card_counts["Total_Cards"].value_counts().sort_index()
)

# Display customer card distribution
print("\n========== CUSTOMER CARD COUNT DISTRIBUTION ==========")

print(customer_card_distribution)

# Calculate customers having exactly one card
customers_with_one_card = (
    customer_card_counts["Total_Cards"] == 1
).sum()

# Calculate customers having multiple cards
customers_with_multiple_cards = (
    customer_card_counts["Total_Cards"] > 1
).sum()

# Calculate percentage of customers with multiple cards
multiple_card_customer_percentage = (
    customers_with_multiple_cards / len(customer_card_counts) * 100
)

# Display single and multiple card customer analysis
print("\n========== SINGLE VS MULTIPLE CARD CUSTOMERS ==========")

print("Customers with One Card:", customers_with_one_card)

print("Customers with Multiple Cards:", customers_with_multiple_cards)

print(
    "Multiple Card Customer Percentage:",
    round(multiple_card_customer_percentage, 2)
)

# Identify maximum cards held by a customer
maximum_cards_per_customer = customer_card_counts["Total_Cards"].max()

# Find customers holding the maximum number of cards
top_card_holders = customer_card_counts[
    customer_card_counts["Total_Cards"] == maximum_cards_per_customer
]

# Display maximum card holding customers
print("\n========== CUSTOMERS WITH MAXIMUM CARDS ==========")

print(top_card_holders)

# Identify top 10 customers by card count
top_10_card_customers = customer_card_counts.sort_values(
    by="Total_Cards",
    ascending=False
).head(10)

# Display top 10 customers
print("\n========== TOP 10 CUSTOMERS BY CARD COUNT ==========")

print(top_10_card_customers)

# Analyse Credit and Debit cards held by each customer
customer_card_type = pd.crosstab(
    cards["CustomerID"],
    cards["CardType"]
)

# Add total cards for each customer
customer_card_type["Total_Cards"] = customer_card_type.sum(axis=1)

# Display card type distribution for top 10 customers
top_10_customer_ids = top_10_card_customers.index

top_10_customer_card_type = customer_card_type.loc[
    top_10_customer_ids
].sort_values(
    by="Total_Cards",
    ascending=False
)

print("\n========== TOP 10 CUSTOMERS: CREDIT VS DEBIT CARDS ==========")

print(top_10_customer_card_type)








# STEP 15: CARD ISSUANCE BY BRANCH ANALYSIS

# Load accounts and branches datasets
accounts = pd.read_csv(
    os.path.join(PROCESSED_DATA_DIR, "accounts.csv")
)

branches = pd.read_csv(
    os.path.join(PROCESSED_DATA_DIR, "branches.csv")
)

# Merge cards with accounts using AccountID
cards_with_accounts = cards.merge(
    accounts[["AccountID", "BranchID"]],
    on="AccountID",
    how="left"
)

# Merge the result with branches using BranchID
cards_with_branches = cards_with_accounts.merge(
    branches[["BranchID", "BranchName", "City", "Region"]],
    on="BranchID",
    how="left"
)

# Display merged dataset information
print("\n========== CARDS WITH BRANCH INFORMATION ==========")

print(cards_with_branches[
    ["CardID", "AccountID", "BranchID", "BranchName", "City", "Region"]
].head())

# Check whether any card is missing branch information
print("\n========== BRANCH MAPPING VALIDATION ==========")

print(
    "Cards without BranchID:",
    cards_with_branches["BranchID"].isna().sum()
)

print(
    "Cards without BranchName:",
    cards_with_branches["BranchName"].isna().sum()
)

# Calculate total cards issued by each branch
branch_card_counts = cards_with_branches.groupby(
    ["BranchID", "BranchName", "City", "Region"]
).agg(
    Total_Cards=("CardID", "count")
).sort_values(
    by="Total_Cards",
    ascending=False
)

print("\n========== BRANCH-WISE CARD ISSUANCE ==========")

print(branch_card_counts)

# Calculate percentage contribution of each branch
branch_card_counts["Card_Percentage"] = (
    branch_card_counts["Total_Cards"]
    / branch_card_counts["Total_Cards"].sum()
    * 100
)

print("\n========== BRANCH-WISE CARD ISSUANCE PERCENTAGE ==========")

print(
    branch_card_counts[
        ["Total_Cards", "Card_Percentage"]
    ].round(2)
)

# Identify highest and lowest card issuing branches
highest_card_branch = branch_card_counts[
    branch_card_counts["Total_Cards"]
    == branch_card_counts["Total_Cards"].max()
]

lowest_card_branch = branch_card_counts[
    branch_card_counts["Total_Cards"]
    == branch_card_counts["Total_Cards"].min()
]

print("\n========== HIGHEST CARD ISSUING BRANCH ==========")

print(highest_card_branch)

print("\n========== LOWEST CARD ISSUING BRANCH ==========")

print(lowest_card_branch)

# Analyse Credit and Debit card issuance by branch
branch_card_type = pd.crosstab(
    cards_with_branches["BranchName"],
    cards_with_branches["CardType"]
)

# Add total cards for every branch
branch_card_type["Total_Cards"] = branch_card_type.sum(axis=1)

# Sort branches by total card issuance
branch_card_type = branch_card_type.sort_values(
    by="Total_Cards",
    ascending=False
)

print("\n========== BRANCH-WISE CREDIT VS DEBIT CARDS ==========")

print(branch_card_type)

# Identify branch with highest Credit card issuance
print("\n========== HIGHEST CREDIT CARD ISSUING BRANCH ==========")

print(branch_card_type["Credit"].idxmax())
print(branch_card_type["Credit"].max())

# Identify branch with highest Debit card issuance
print("\n========== HIGHEST DEBIT CARD ISSUING BRANCH ==========")

print(branch_card_type["Debit"].idxmax())
print(branch_card_type["Debit"].max())








# STEP 16: CARD ISSUANCE BY REGION ANALYSIS

# Calculate total cards issued in each region
region_card_counts = cards_with_branches.groupby("Region").agg(
    Total_Cards=("CardID", "count")
)

# Sort regions by total card issuance
region_card_counts = region_card_counts.sort_values(
    by="Total_Cards",
    ascending=False
)

print("\n========== REGION-WISE CARD ISSUANCE ==========")

print(region_card_counts)

# Calculate percentage contribution of each region
region_card_counts["Card_Percentage"] = (
    region_card_counts["Total_Cards"]
    / region_card_counts["Total_Cards"].sum()
    * 100
)

print("\n========== REGION-WISE CARD ISSUANCE PERCENTAGE ==========")

print(region_card_counts.round(2))

# Identify highest and lowest card issuing regions
highest_card_region = region_card_counts[
    region_card_counts["Total_Cards"]
    == region_card_counts["Total_Cards"].max()
]

lowest_card_region = region_card_counts[
    region_card_counts["Total_Cards"]
    == region_card_counts["Total_Cards"].min()
]

print("\n========== HIGHEST CARD ISSUING REGION ==========")

print(highest_card_region)

print("\n========== LOWEST CARD ISSUING REGION ==========")

print(lowest_card_region)

# Analyse Credit and Debit cards by region
region_card_type = pd.crosstab(
    cards_with_branches["Region"],
    cards_with_branches["CardType"]
)

# Add total cards for each region
region_card_type["Total_Cards"] = region_card_type.sum(axis=1)

# Sort regions by total card issuance
region_card_type = region_card_type.sort_values(
    by="Total_Cards",
    ascending=False
)

print("\n========== REGION-WISE CREDIT VS DEBIT CARDS ==========")

print(region_card_type)

# Calculate Credit and Debit card percentages within each region
region_card_type_percentage = (
    region_card_type[["Credit", "Debit"]]
    .div(region_card_type["Total_Cards"], axis=0)
    * 100
)

print("\n========== REGION-WISE CARD TYPE PERCENTAGE ==========")

print(region_card_type_percentage.round(2))

# Identify region with highest Credit card issuance
print("\n========== HIGHEST CREDIT CARD ISSUING REGION ==========")

print(region_card_type["Credit"].idxmax())
print(region_card_type["Credit"].max())

# Identify region with highest Debit card issuance
print("\n========== HIGHEST DEBIT CARD ISSUING REGION ==========")

print(region_card_type["Debit"].idxmax())
print(region_card_type["Debit"].max())

# Display total card count across all regions
print("\n========== TOTAL CARDS ACROSS REGIONS ==========")

print("Total Cards:", region_card_counts["Total_Cards"].sum())

print("Total Regions:", len(region_card_counts))










# STEP 17: CARD EXPIRY ANALYSIS

# 1. EXPIRY YEAR DISTRIBUTION

# Count cards according to expiry year
expiry_year_counts = cards["ExpiryYear"].value_counts().sort_index()

print("\n========== CARD EXPIRY YEAR DISTRIBUTION ==========")

print(expiry_year_counts)

# Calculate expiry year percentage
expiry_year_percentage = (
    expiry_year_counts / len(cards) * 100
)

print("\n========== CARD EXPIRY YEAR PERCENTAGE ==========")

print(expiry_year_percentage.round(2))

# Identify year with highest and lowest card expiry count
print("\n========== HIGHEST AND LOWEST CARD EXPIRY YEAR ==========")

print("Highest Expiry Year:", expiry_year_counts.idxmax())
print("Highest Expiry Count:", expiry_year_counts.max())

print("Lowest Expiry Year:", expiry_year_counts.idxmin())
print("Lowest Expiry Count:", expiry_year_counts.min())


# 2. EXPIRED VS NON-EXPIRED CARDS

# Define current year
current_year = 2026

# Identify cards whose expiry year is before current year
expired_by_year = cards[cards["ExpiryYear"] < current_year]

# Identify cards whose expiry year is current year or later
not_expired_by_year = cards[cards["ExpiryYear"] >= current_year]

print("\n========== EXPIRED VS NON-EXPIRED CARDS BY YEAR ==========")

print("Cards Expired Before 2026:", len(expired_by_year))

print("Cards Not Expired Before 2026:", len(not_expired_by_year))

# Calculate percentage of both groups
print(
    "Expired Percentage:",
    round(len(expired_by_year) / len(cards) * 100, 2)
)

print(
    "Not Expired Percentage:",
    round(len(not_expired_by_year) / len(cards) * 100, 2)
)


# 3. CARD STATUS VS EXPIRY YEAR

# Create cross-tabulation between card status and expiry year
status_vs_expiry = pd.crosstab(
    cards["CardStatus"],
    cards["ExpiryYear"],
    margins=True
)

print("\n========== CARD STATUS VS EXPIRY YEAR ==========")

print(status_vs_expiry)


# 4. CARD TYPE VS EXPIRY YEAR

# Create cross-tabulation between card type and expiry year
type_vs_expiry = pd.crosstab(
    cards["CardType"],
    cards["ExpiryYear"],
    margins=True
)

print("\n========== CARD TYPE VS EXPIRY YEAR ==========")

print(type_vs_expiry)


# 5. YEAR-WISE CARD EXPIRY TREND

# Group cards by expiry year and card type
expiry_trend = pd.crosstab(
    cards["ExpiryYear"],
    cards["CardType"]
)

# Add total cards for each expiry year
expiry_trend["Total_Cards"] = expiry_trend.sum(axis=1)

print("\n========== YEAR-WISE CARD EXPIRY TREND ==========")

print(expiry_trend)

# Identify the year with maximum Credit card expiry
print("\n========== CREDIT CARD EXPIRY PEAK YEAR ==========")

print("Year:", expiry_trend["Credit"].idxmax())
print("Credit Cards:", expiry_trend["Credit"].max())

# Identify the year with maximum Debit card expiry
print("\n========== DEBIT CARD EXPIRY PEAK YEAR ==========")

print("Year:", expiry_trend["Debit"].idxmax())
print("Debit Cards:", expiry_trend["Debit"].max())


# 6. FINAL EXPIRY VALIDATION

print("\n========== CARD EXPIRY VALIDATION ==========")

print("Total Cards:", len(cards))

print("Total Cards Across Expiry Years:", expiry_year_counts.sum())

print("Unique Expiry Years:", cards["ExpiryYear"].nunique())

print(
    "Total Cards Across Status:",
    status_vs_expiry.loc["All"].sum()
)









# STEP 18: FINAL CARD BUSINESS INSIGHTS

# 1. OVERALL CARD SUMMARY
total_cards = len(cards)
unique_customers = cards["CustomerID"].nunique()
unique_accounts = cards["AccountID"].nunique()

print("\n========== OVERALL CARD SUMMARY ==========")
print("Total Cards:", total_cards)
print("Unique Customers:", unique_customers)
print("Unique Accounts:", unique_accounts)


# 2. CARD TYPE INSIGHTS
card_type_counts = cards["CardType"].value_counts()
most_common_card_type = card_type_counts.idxmax()

print("\n========== CARD TYPE INSIGHTS ==========")
print("Most Common Card Type:", most_common_card_type)
print("Credit Cards:", card_type_counts.get("Credit", 0))
print("Debit Cards:", card_type_counts.get("Debit", 0))
print(
    "Credit Card Percentage:",
    round(card_type_counts.get("Credit", 0) / total_cards * 100, 2)
)
print(
    "Debit Card Percentage:",
    round(card_type_counts.get("Debit", 0) / total_cards * 100, 2)
)


# 3. CARD STATUS INSIGHTS
status_counts = cards["CardStatus"].value_counts()
most_common_status = status_counts.idxmax()
least_common_status = status_counts.idxmin()

print("\n========== CARD STATUS INSIGHTS ==========")
print("Most Common Card Status:", most_common_status)
print("Active Cards:", status_counts.get("Active", 0))
print("Blocked Cards:", status_counts.get("Blocked", 0))
print("Closed Cards:", status_counts.get("Closed", 0))
print("Expired Cards:", status_counts.get("Expired", 0))
print("Least Common Card Status:", least_common_status)


# 4. CREDIT LIMIT INSIGHTS
total_credit_limit = cards["CreditLimit"].sum()
average_credit_limit = cards["CreditLimit"].mean()

non_zero_limit_cards = cards[cards["CreditLimit"] > 0]
zero_limit_cards = cards[cards["CreditLimit"] == 0]

credit_only = cards[cards["CardType"] == "Credit"]
debit_only = cards[cards["CardType"] == "Debit"]

print("\n========== CREDIT LIMIT INSIGHTS ==========")
print("Total Credit Limit: ₹", round(total_credit_limit, 2))
print("Average Credit Limit Across All Cards: ₹", round(average_credit_limit, 2))
print("Zero Limit Cards:", len(zero_limit_cards))
print("Non-Zero Limit Cards:", len(non_zero_limit_cards))
print(
    "Zero Limit Card Percentage:",
    round(len(zero_limit_cards) / total_cards * 100, 2)
)
print(
    "Average Non-Zero Credit Card Limit: ₹",
    round(credit_only.loc[credit_only["CreditLimit"] > 0, "CreditLimit"].mean(), 2)
)
print(
    "Average Non-Zero Debit Card Limit: ₹",
    round(debit_only.loc[debit_only["CreditLimit"] > 0, "CreditLimit"].mean(), 2)
)


# 5. CUSTOMER-WISE CARD INSIGHTS
customer_card_counts = cards.groupby("CustomerID").size()

customers_with_multiple_cards = (customer_card_counts > 1).sum()
maximum_cards_per_customer = customer_card_counts.max()
customer_with_most_cards = customer_card_counts.idxmax()

print("\n========== CUSTOMER-WISE CARD INSIGHTS ==========")
print("Customers with Multiple Cards:", customers_with_multiple_cards)
print(
    "Multiple Card Customer Percentage:",
    round(customers_with_multiple_cards / unique_customers * 100, 2)
)
print("Maximum Cards Held by One Customer:", maximum_cards_per_customer)
print("Customer with Most Cards:", customer_with_most_cards)


# 6. BRANCH-WISE CARD INSIGHTS
cards_with_branch = cards.merge(
    accounts[["AccountID", "BranchID"]],
    on="AccountID",
    how="left"
)

cards_with_branch = cards_with_branch.merge(
    branches[["BranchID", "BranchName", "Region"]],
    on="BranchID",
    how="left"
)

branch_card_counts = (
    cards_with_branch
    .groupby(["BranchID", "BranchName"])
    .size()
    .sort_values(ascending=False)
)

highest_card_branch = branch_card_counts.idxmax()
lowest_card_branch = branch_card_counts.idxmin()

print("\n========== BRANCH-WISE CARD INSIGHTS ==========")
print("Total Branches with Cards:", branch_card_counts.shape[0])
print("Branch with Highest Cards:", highest_card_branch[1])
print("Highest Branch Card Count:", branch_card_counts.max())
print("Branch with Lowest Cards:", lowest_card_branch[1])
print("Lowest Branch Card Count:", branch_card_counts.min())


# 7. REGION-WISE CARD INSIGHTS
region_card_counts = cards_with_branch["Region"].value_counts()

print("\n========== REGION-WISE CARD INSIGHTS ==========")
print("Region with Highest Cards:", region_card_counts.idxmax())
print("Highest Region Card Count:", region_card_counts.max())
print("Region with Lowest Cards:", region_card_counts.idxmin())
print("Lowest Region Card Count:", region_card_counts.min())


# 8. CARD ISSUANCE INSIGHTS
cards["IssueDate"] = pd.to_datetime(cards["IssueDate"])

cards["IssueYear"] = cards["IssueDate"].dt.year
cards["IssueMonth"] = cards["IssueDate"].dt.month

yearly_issuance = cards["IssueYear"].value_counts().sort_index()
monthly_issuance = cards["IssueMonth"].value_counts().sort_index()

highest_issuance_year = yearly_issuance.idxmax()
highest_issuance_month = monthly_issuance.idxmax()

month_names = {
    1: "January",
    2: "February",
    3: "March",
    4: "April",
    5: "May",
    6: "June",
    7: "July",
    8: "August",
    9: "September",
    10: "October",
    11: "November",
    12: "December"
}

print("\n========== CARD ISSUANCE INSIGHTS ==========")
print("Year with Highest Card Issuance:", highest_issuance_year)
print("Highest Yearly Issuance Count:", yearly_issuance.max())
print("Month with Highest Card Issuance:", month_names[highest_issuance_month])
print("Highest Monthly Issuance Count:", monthly_issuance.max())


# 9. CARD EXPIRY INSIGHTS
expiry_year_counts = cards["ExpiryYear"].value_counts().sort_index()

highest_expiry_year = expiry_year_counts.idxmax()
lowest_expiry_year = expiry_year_counts.idxmin()

print("\n========== CARD EXPIRY INSIGHTS ==========")
print("Year with Highest Card Expiry:", highest_expiry_year)
print("Cards Expiring in Highest Year:", expiry_year_counts.max())
print("Year with Lowest Card Expiry:", lowest_expiry_year)
print("Cards Expiring in Lowest Year:", expiry_year_counts.min())


# 10. FINAL CARD ANALYSIS VALIDATION
print("\n========== FINAL CARD ANALYSIS VALIDATION ==========")
print("Total Cards:", total_cards)
print("Total Cards by Card Type:", card_type_counts.sum())
print("Total Cards by Card Status:", status_counts.sum())
print("Total Cards by Expiry Year:", expiry_year_counts.sum())
print("Total Cards Mapped to Branches:", cards_with_branch["BranchName"].notna().sum())