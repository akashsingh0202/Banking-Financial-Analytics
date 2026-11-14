
# ============================================================
# BANKING & FINANCIAL ANALYTICS
# PHASE 4.6 - LOAN VISUALIZATION
# ============================================================

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ============================================================
# STEP 1: PROJECT SETUP
# ============================================================

PROJECT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

LOAN_FILE = os.path.join(
    PROJECT_DIR,
    "dataset",
    "processed",
    "loans.csv"
)

OUTPUT_DIR = os.path.join(
    PROJECT_DIR,
    "reports",
    "figures",
    "loans"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

loans = pd.read_csv(LOAN_FILE)

sns.set_theme(style="whitegrid", palette="deep")


# ============================================================
# STEP 2: COLUMN NAME DETECTION
# ============================================================

print("\n========== LOAN DATASET COLUMNS ==========")
print(loans.columns.tolist())


def find_column(possible_names):
    for name in possible_names:
        if name in loans.columns:
            return name
    return None


loan_type_col = find_column([
    "LoanType", "LoanCategory", "Loan_Type", "Type"
])

loan_status_col = find_column([
    "LoanStatus", "Status", "Loan_Status"
])

loan_amount_col = find_column([
    "LoanAmount", "PrincipalAmount", "Amount", "Loan_Amount"
])

interest_col = find_column([
    "InterestRate", "Interest_Rate", "RateOfInterest"
])

tenure_col = find_column([
    "LoanTenure", "Tenure", "TenureMonths", "LoanTerm"
])

loan_date_col = find_column([
    "ApplicationDate", "LoanDate", "IssueDate",
    "DisbursementDate", "StartDate"
])

branch_col = find_column([
    "BranchID", "BranchId", "Branch_ID"
])

customer_col = find_column([
    "CustomerID", "CustomerId", "Customer_ID"
])


# ============================================================
# STEP 3: HELPER FUNCTION FOR SAVING CHARTS
# ============================================================

def save_chart(filename):
    plt.tight_layout()

    plt.savefig(
        os.path.join(OUTPUT_DIR, filename),
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()


# ============================================================
# STEP 4: LOAN TYPE DISTRIBUTION
# ============================================================

if loan_type_col:

    plt.figure(figsize=(10, 6))

    sns.countplot(
        data=loans,
        x=loan_type_col,
        order=loans[loan_type_col].value_counts().index
    )

    plt.title("Loan Type Distribution")
    plt.xlabel("Loan Type")
    plt.ylabel("Number of Loans")
    plt.xticks(rotation=30)

    save_chart("01_loan_type_distribution.png")


# ============================================================
# STEP 5: LOAN TYPE PERCENTAGE
# ============================================================

if loan_type_col:

    loan_type_percentage = (
        loans[loan_type_col].value_counts(normalize=True) * 100
    )

    plt.figure(figsize=(8, 8))

    plt.pie(
        loan_type_percentage.values,
        labels=loan_type_percentage.index,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"width": 0.4}
    )

    plt.title("Loan Type Percentage")

    save_chart("02_loan_type_percentage.png")


# ============================================================
# STEP 6: LOAN STATUS DISTRIBUTION
# ============================================================

if loan_status_col:

    plt.figure(figsize=(10, 6))

    sns.countplot(
        data=loans,
        x=loan_status_col,
        order=loans[loan_status_col].value_counts().index
    )

    plt.title("Loan Status Distribution")
    plt.xlabel("Loan Status")
    plt.ylabel("Number of Loans")
    plt.xticks(rotation=30)

    save_chart("03_loan_status_distribution.png")


# ============================================================
# STEP 7: LOAN STATUS PERCENTAGE
# ============================================================

if loan_status_col:

    status_percentage = (
        loans[loan_status_col].value_counts(normalize=True) * 100
    )

    plt.figure(figsize=(8, 8))

    plt.pie(
        status_percentage.values,
        labels=status_percentage.index,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"width": 0.4}
    )

    plt.title("Loan Status Percentage")

    save_chart("04_loan_status_percentage.png")


# ============================================================
# STEP 8: LOAN AMOUNT DISTRIBUTION
# ============================================================

if loan_amount_col:

    plt.figure(figsize=(10, 6))

    sns.histplot(
        data=loans,
        x=loan_amount_col,
        bins=30,
        kde=True
    )

    plt.title("Loan Amount Distribution")
    plt.xlabel("Loan Amount")
    plt.ylabel("Frequency")

    save_chart("05_loan_amount_distribution.png")


# ============================================================
# STEP 9: LOAN AMOUNT BY LOAN TYPE
# ============================================================

if loan_amount_col and loan_type_col:

    plt.figure(figsize=(12, 6))

    sns.boxplot(
        data=loans,
        x=loan_type_col,
        y=loan_amount_col
    )

    plt.title("Loan Amount by Loan Type")
    plt.xlabel("Loan Type")
    plt.ylabel("Loan Amount")
    plt.xticks(rotation=30)

    save_chart("06_loan_amount_by_type.png")


# ============================================================
# STEP 10: AVERAGE LOAN AMOUNT BY TYPE
# ============================================================

if loan_amount_col and loan_type_col:

    avg_loan_amount = (
        loans.groupby(loan_type_col)[loan_amount_col]
        .mean()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(10, 6))

    sns.barplot(
        x=avg_loan_amount.index,
        y=avg_loan_amount.values
    )

    plt.title("Average Loan Amount by Loan Type")
    plt.xlabel("Loan Type")
    plt.ylabel("Average Loan Amount")
    plt.xticks(rotation=30)

    save_chart("07_average_loan_amount_by_type.png")


# ============================================================
# STEP 11: INTEREST RATE DISTRIBUTION
# ============================================================

if interest_col:

    plt.figure(figsize=(10, 6))

    sns.histplot(
        data=loans,
        x=interest_col,
        bins=30,
        kde=True
    )

    plt.title("Loan Interest Rate Distribution")
    plt.xlabel("Interest Rate")
    plt.ylabel("Frequency")

    save_chart("08_interest_rate_distribution.png")


# ============================================================
# STEP 12: INTEREST RATE BY LOAN TYPE
# ============================================================

if interest_col and loan_type_col:

    plt.figure(figsize=(12, 6))

    sns.boxplot(
        data=loans,
        x=loan_type_col,
        y=interest_col
    )

    plt.title("Interest Rate by Loan Type")
    plt.xlabel("Loan Type")
    plt.ylabel("Interest Rate")
    plt.xticks(rotation=30)

    save_chart("09_interest_rate_by_type.png")


# ============================================================
# STEP 13: LOAN TENURE DISTRIBUTION
# ============================================================

if tenure_col:

    plt.figure(figsize=(10, 6))

    sns.histplot(
        data=loans,
        x=tenure_col,
        bins=25,
        kde=True
    )

    plt.title("Loan Tenure Distribution")
    plt.xlabel("Loan Tenure")
    plt.ylabel("Number of Loans")

    save_chart("10_loan_tenure_distribution.png")


# ============================================================
# STEP 14: LOAN TYPE VS LOAN STATUS
# ============================================================

if loan_type_col and loan_status_col:

    type_status = pd.crosstab(
        loans[loan_type_col],
        loans[loan_status_col]
    )

    type_status.plot(
        kind="bar",
        stacked=True,
        figsize=(12, 6)
    )

    plt.title("Loan Type vs Loan Status")
    plt.xlabel("Loan Type")
    plt.ylabel("Number of Loans")
    plt.xticks(rotation=30)
    plt.legend(title="Loan Status")

    save_chart("11_loan_type_vs_status.png")


# ============================================================
# STEP 15: BRANCH-WISE LOAN DISTRIBUTION
# ============================================================

if branch_col:

    branch_counts = (
        loans[branch_col]
        .value_counts()
        .head(15)
        .sort_values()
    )

    plt.figure(figsize=(10, 7))

    sns.barplot(
        x=branch_counts.values,
        y=branch_counts.index.astype(str)
    )

    plt.title("Top 15 Branches by Loan Count")
    plt.xlabel("Number of Loans")
    plt.ylabel("Branch ID")

    save_chart("12_branch_wise_loan_distribution.png")


# ============================================================
# STEP 16: YEAR-WISE LOAN TREND
# ============================================================

if loan_date_col:

    loans[loan_date_col] = pd.to_datetime(
        loans[loan_date_col],
        errors="coerce"
    )

    loans["LoanYear"] = loans[loan_date_col].dt.year

    yearly_loans = (
        loans.groupby("LoanYear")
        .size()
        .dropna()
    )

    if not yearly_loans.empty:

        plt.figure(figsize=(10, 6))

        sns.lineplot(
            x=yearly_loans.index,
            y=yearly_loans.values,
            marker="o",
            linewidth=2
        )

        plt.title("Year-wise Loan Trend")
        plt.xlabel("Year")
        plt.ylabel("Number of Loans")

        save_chart("13_yearly_loan_trend.png")


# ============================================================
# STEP 17: LOAN ANALYSIS DASHBOARD
# ============================================================

fig, axes = plt.subplots(
    2, 2,
    figsize=(16, 11)
)

if loan_type_col:

    sns.countplot(
        data=loans,
        x=loan_type_col,
        ax=axes[0, 0]
    )

    axes[0, 0].set_title("Loan Type Distribution")
    axes[0, 0].tick_params(axis="x", rotation=25)

else:
    axes[0, 0].text(0.5, 0.5, "Loan type unavailable",
                    ha="center", va="center")


if loan_status_col:

    sns.countplot(
        data=loans,
        x=loan_status_col,
        ax=axes[0, 1]
    )

    axes[0, 1].set_title("Loan Status Distribution")
    axes[0, 1].tick_params(axis="x", rotation=25)

else:
    axes[0, 1].text(0.5, 0.5, "Loan status unavailable",
                    ha="center", va="center")


if loan_amount_col:

    sns.histplot(
        data=loans,
        x=loan_amount_col,
        bins=30,
        kde=True,
        ax=axes[1, 0]
    )

    axes[1, 0].set_title("Loan Amount Distribution")

else:
    axes[1, 0].text(0.5, 0.5, "Loan amount unavailable",
                    ha="center", va="center")


if interest_col:

    sns.histplot(
        data=loans,
        x=interest_col,
        bins=25,
        kde=True,
        ax=axes[1, 1]
    )

    axes[1, 1].set_title("Interest Rate Distribution")

else:
    axes[1, 1].text(0.5, 0.5, "Interest rate unavailable",
                    ha="center", va="center")


fig.suptitle(
    "Banking Loan Analysis Dashboard",
    fontsize=18,
    fontweight="bold"
)

plt.tight_layout(rect=[0, 0, 1, 0.96])

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "14_loan_analysis_dashboard.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# ============================================================
# FINAL SUMMARY
# ============================================================

print("\n========== LOAN VISUALIZATION SUMMARY ==========")

print("Loan Dataset Shape:", loans.shape)

print("Detected Loan Type Column:", loan_type_col)
print("Detected Loan Status Column:", loan_status_col)
print("Detected Loan Amount Column:", loan_amount_col)
print("Detected Interest Rate Column:", interest_col)
print("Detected Tenure Column:", tenure_col)
print("Detected Date Column:", loan_date_col)
print("Detected Branch Column:", branch_col)

print("\nLoan Visualization Folder:")
print(OUTPUT_DIR)

print("\n========== LOAN VISUALIZATION COMPLETED ==========")
