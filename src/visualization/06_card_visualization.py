
# ============================================================
# BANKING & FINANCIAL ANALYTICS
# PHASE 4.7 - CARD VISUALIZATION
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

CARD_FILE = os.path.join(
    PROJECT_DIR,
    "dataset",
    "processed",
    "cards.csv"
)

OUTPUT_DIR = os.path.join(
    PROJECT_DIR,
    "reports",
    "figures",
    "cards"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

cards = pd.read_csv(CARD_FILE)

sns.set_theme(style="whitegrid", palette="deep")


# ============================================================
# STEP 2: COLUMN DETECTION
# ============================================================

print("\n========== CARD DATASET COLUMNS ==========")
print(cards.columns.tolist())


def find_column(possible_names):

    for name in possible_names:

        if name in cards.columns:
            return name

    return None


card_type_col = find_column([
    "CardType",
    "CardCategory",
    "Card_Type",
    "Type"
])

card_status_col = find_column([
    "CardStatus",
    "Status",
    "Card_Status"
])

credit_limit_col = find_column([
    "CreditLimit",
    "Credit_Limit",
    "CardLimit",
    "Limit"
])

card_network_col = find_column([
    "CardNetwork",
    "Network",
    "CardProvider",
    "Provider"
])

branch_col = find_column([
    "BranchID",
    "BranchId",
    "Branch_ID"
])

issue_date_col = find_column([
    "IssueDate",
    "CardIssueDate",
    "IssuedDate",
    "CardIssuedDate"
])

expiry_date_col = find_column([
    "ExpiryDate",
    "ExpirationDate",
    "CardExpiryDate",
    "Expiry_Date"
])


# ============================================================
# STEP 3: CHART SAVING FUNCTION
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
# STEP 4: CARD TYPE DISTRIBUTION
# ============================================================

if card_type_col:

    plt.figure(figsize=(10, 6))

    sns.countplot(
        data=cards,
        x=card_type_col,
        order=cards[card_type_col].value_counts().index
    )

    plt.title("Card Type Distribution")
    plt.xlabel("Card Type")
    plt.ylabel("Number of Cards")
    plt.xticks(rotation=30)

    save_chart("01_card_type_distribution.png")


# ============================================================
# STEP 5: CARD TYPE PERCENTAGE
# ============================================================

if card_type_col:

    type_percentage = (
        cards[card_type_col].value_counts(normalize=True) * 100
    )

    plt.figure(figsize=(8, 8))

    plt.pie(
        type_percentage.values,
        labels=type_percentage.index,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"width": 0.4}
    )

    plt.title("Card Type Percentage")

    save_chart("02_card_type_percentage.png")


# ============================================================
# STEP 6: CARD STATUS DISTRIBUTION
# ============================================================

if card_status_col:

    plt.figure(figsize=(10, 6))

    sns.countplot(
        data=cards,
        x=card_status_col,
        order=cards[card_status_col].value_counts().index
    )

    plt.title("Card Status Distribution")
    plt.xlabel("Card Status")
    plt.ylabel("Number of Cards")
    plt.xticks(rotation=30)

    save_chart("03_card_status_distribution.png")


# ============================================================
# STEP 7: CARD STATUS PERCENTAGE
# ============================================================

if card_status_col:

    status_percentage = (
        cards[card_status_col].value_counts(normalize=True) * 100
    )

    plt.figure(figsize=(8, 8))

    plt.pie(
        status_percentage.values,
        labels=status_percentage.index,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"width": 0.4}
    )

    plt.title("Card Status Percentage")

    save_chart("04_card_status_percentage.png")


# ============================================================
# STEP 8: CREDIT LIMIT DISTRIBUTION
# ============================================================

if credit_limit_col:

    cards[credit_limit_col] = pd.to_numeric(
        cards[credit_limit_col],
        errors="coerce"
    )

    plt.figure(figsize=(10, 6))

    sns.histplot(
        data=cards,
        x=credit_limit_col,
        bins=30,
        kde=True
    )

    plt.title("Credit Limit Distribution")
    plt.xlabel("Credit Limit")
    plt.ylabel("Number of Cards")

    save_chart("05_credit_limit_distribution.png")


# ============================================================
# STEP 9: CREDIT LIMIT BY CARD TYPE
# ============================================================

if credit_limit_col and card_type_col:

    plt.figure(figsize=(12, 6))

    sns.boxplot(
        data=cards,
        x=card_type_col,
        y=credit_limit_col
    )

    plt.title("Credit Limit by Card Type")
    plt.xlabel("Card Type")
    plt.ylabel("Credit Limit")
    plt.xticks(rotation=30)

    save_chart("06_credit_limit_by_card_type.png")


# ============================================================
# STEP 10: AVERAGE CREDIT LIMIT BY CARD TYPE
# ============================================================

if credit_limit_col and card_type_col:

    avg_credit_limit = (
        cards.groupby(card_type_col)[credit_limit_col]
        .mean()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(10, 6))

    sns.barplot(
        x=avg_credit_limit.index,
        y=avg_credit_limit.values
    )

    plt.title("Average Credit Limit by Card Type")
    plt.xlabel("Card Type")
    plt.ylabel("Average Credit Limit")
    plt.xticks(rotation=30)

    save_chart("07_average_credit_limit_by_type.png")


# ============================================================
# STEP 11: CARD NETWORK DISTRIBUTION
# ============================================================

if card_network_col:

    plt.figure(figsize=(10, 6))

    sns.countplot(
        data=cards,
        x=card_network_col,
        order=cards[card_network_col].value_counts().index
    )

    plt.title("Card Network Distribution")
    plt.xlabel("Card Network")
    plt.ylabel("Number of Cards")
    plt.xticks(rotation=30)

    save_chart("08_card_network_distribution.png")


# ============================================================
# STEP 12: CARD NETWORK PERCENTAGE
# ============================================================

if card_network_col:

    network_percentage = (
        cards[card_network_col].value_counts(normalize=True) * 100
    )

    plt.figure(figsize=(8, 8))

    plt.pie(
        network_percentage.values,
        labels=network_percentage.index,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"width": 0.4}
    )

    plt.title("Card Network Percentage")

    save_chart("09_card_network_percentage.png")


# ============================================================
# STEP 13: CARD TYPE VS CARD STATUS
# ============================================================

if card_type_col and card_status_col:

    type_status = pd.crosstab(
        cards[card_type_col],
        cards[card_status_col]
    )

    type_status.plot(
        kind="bar",
        stacked=True,
        figsize=(12, 6)
    )

    plt.title("Card Type vs Card Status")
    plt.xlabel("Card Type")
    plt.ylabel("Number of Cards")
    plt.xticks(rotation=30)
    plt.legend(title="Card Status")

    save_chart("10_card_type_vs_status.png")


# ============================================================
# STEP 14: BRANCH-WISE CARD DISTRIBUTION
# ============================================================

if branch_col:

    branch_counts = (
        cards[branch_col]
        .value_counts()
        .head(15)
        .sort_values()
    )

    plt.figure(figsize=(10, 7))

    sns.barplot(
        x=branch_counts.values,
        y=branch_counts.index.astype(str)
    )

    plt.title("Top 15 Branches by Card Count")
    plt.xlabel("Number of Cards")
    plt.ylabel("Branch ID")

    save_chart("11_branch_wise_card_distribution.png")


# ============================================================
# STEP 15: YEAR-WISE CARD ISSUANCE TREND
# ============================================================

if issue_date_col:

    cards[issue_date_col] = pd.to_datetime(
        cards[issue_date_col],
        errors="coerce"
    )

    cards["IssueYear"] = cards[issue_date_col].dt.year

    yearly_issuance = (
        cards.groupby("IssueYear")
        .size()
        .dropna()
    )

    if not yearly_issuance.empty:

        plt.figure(figsize=(10, 6))

        sns.lineplot(
            x=yearly_issuance.index,
            y=yearly_issuance.values,
            marker="o",
            linewidth=2
        )

        plt.title("Year-wise Card Issuance Trend")
        plt.xlabel("Year")
        plt.ylabel("Number of Cards")

        save_chart("12_yearly_card_issuance_trend.png")


# ============================================================
# STEP 16: CARD EXPIRY ANALYSIS
# ============================================================

if expiry_date_col:

    cards[expiry_date_col] = pd.to_datetime(
        cards[expiry_date_col],
        errors="coerce"
    )

    expiry_yearly = (
        cards[expiry_date_col]
        .dropna()
        .dt.year
        .value_counts()
        .sort_index()
    )

    if not expiry_yearly.empty:

        plt.figure(figsize=(10, 6))

        sns.barplot(
            x=expiry_yearly.index.astype(str),
            y=expiry_yearly.values
        )

        plt.title("Year-wise Card Expiry Analysis")
        plt.xlabel("Expiry Year")
        plt.ylabel("Number of Cards")

        save_chart("13_card_expiry_analysis.png")


# ============================================================
# STEP 17: CARD ANALYSIS DASHBOARD
# ============================================================

fig, axes = plt.subplots(
    2,
    2,
    figsize=(16, 11)
)


# 1. Card Type

if card_type_col:

    sns.countplot(
        data=cards,
        x=card_type_col,
        ax=axes[0, 0]
    )

    axes[0, 0].set_title("Card Type Distribution")
    axes[0, 0].tick_params(axis="x", rotation=25)

else:

    axes[0, 0].text(
        0.5, 0.5,
        "Card Type Unavailable",
        ha="center",
        va="center"
    )


# 2. Card Status

if card_status_col:

    sns.countplot(
        data=cards,
        x=card_status_col,
        ax=axes[0, 1]
    )

    axes[0, 1].set_title("Card Status Distribution")
    axes[0, 1].tick_params(axis="x", rotation=25)

else:

    axes[0, 1].text(
        0.5, 0.5,
        "Card Status Unavailable",
        ha="center",
        va="center"
    )


# 3. Credit Limit

if credit_limit_col:

    sns.histplot(
        data=cards,
        x=credit_limit_col,
        bins=30,
        kde=True,
        ax=axes[1, 0]
    )

    axes[1, 0].set_title("Credit Limit Distribution")

else:

    axes[1, 0].text(
        0.5, 0.5,
        "Credit Limit Unavailable",
        ha="center",
        va="center"
    )


# 4. Card Network

if card_network_col:

    sns.countplot(
        data=cards,
        x=card_network_col,
        ax=axes[1, 1]
    )

    axes[1, 1].set_title("Card Network Distribution")
    axes[1, 1].tick_params(axis="x", rotation=25)

else:

    axes[1, 1].text(
        0.5, 0.5,
        "Card Network Unavailable",
        ha="center",
        va="center"
    )


fig.suptitle(
    "Banking Card Analysis Dashboard",
    fontsize=18,
    fontweight="bold"
)

plt.tight_layout(rect=[0, 0, 1, 0.96])

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "14_card_analysis_dashboard.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# ============================================================
# STEP 18: FINAL SUMMARY
# ============================================================

print("\n========== CARD VISUALIZATION SUMMARY ==========")

print("Card Dataset Shape:", cards.shape)

print("Card Type Column:", card_type_col)
print("Card Status Column:", card_status_col)
print("Credit Limit Column:", credit_limit_col)
print("Card Network Column:", card_network_col)
print("Branch Column:", branch_col)
print("Issue Date Column:", issue_date_col)
print("Expiry Date Column:", expiry_date_col)

print("\nOutput Directory:")
print(OUTPUT_DIR)

print("\n========== CARD VISUALIZATION COMPLETED ==========")





# ============================================================
# STEP 19: CREDIT LIMIT ZERO VS NON-ZERO DISTRIBUTION
# Replaces: 08_card_network_distribution.png
# ============================================================

cards["CreditLimitCategory"] = cards["CreditLimit"].apply(
    lambda value: "Zero Credit Limit"
    if value == 0
    else "Non-Zero Credit Limit"
)

plt.figure(figsize=(10, 6))

sns.countplot(
    data=cards,
    x="CreditLimitCategory",
    order=["Zero Credit Limit", "Non-Zero Credit Limit"]
)

plt.title("Zero vs Non-Zero Credit Limit Distribution")
plt.xlabel("Credit Limit Category")
plt.ylabel("Number of Cards")

save_chart("08_card_network_distribution.png")


# ============================================================
# STEP 20: CREDIT LIMIT CATEGORY PERCENTAGE
# Replaces: 09_card_network_percentage.png
# ============================================================

limit_percentage = (
    cards["CreditLimitCategory"]
    .value_counts(normalize=True) * 100
)

plt.figure(figsize=(8, 8))

plt.pie(
    limit_percentage.values,
    labels=limit_percentage.index,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4}
)

plt.title("Credit Limit Category Percentage")

save_chart("09_card_network_percentage.png")


# ============================================================
# STEP 21: AVERAGE CREDIT LIMIT BY CARD STATUS
# Replaces: 11_branch_wise_card_distribution.png
# ============================================================

average_limit_by_status = (
    cards.groupby("CardStatus")["CreditLimit"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=average_limit_by_status.index,
    y=average_limit_by_status.values
)

plt.title("Average Credit Limit by Card Status")
plt.xlabel("Card Status")
plt.ylabel("Average Credit Limit")
plt.xticks(rotation=30)

save_chart("11_branch_wise_card_distribution.png")


# ============================================================
# STEP 22: ZERO CREDIT LIMIT BY CARD TYPE
# Replaces: 13_card_expiry_analysis.png
# ============================================================

zero_limit_by_type = (
    cards[cards["CreditLimit"] == 0]
    .groupby("CardType")
    .size()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=zero_limit_by_type.index,
    y=zero_limit_by_type.values
)

plt.title("Zero Credit Limit Cards by Card Type")
plt.xlabel("Card Type")
plt.ylabel("Number of Cards")

save_chart("13_card_expiry_analysis.png")


# ============================================================
# FINAL CORRECTED CARD VISUALIZATION SUMMARY
# ============================================================

print("\n========== CORRECTED CARD VISUALIZATION ==========")

print("Total Cards:", len(cards))

print("\nCredit Limit Category:")
print(cards["CreditLimitCategory"].value_counts())

print("\nZero Credit Limit by Card Type:")
print(zero_limit_by_type)

print("\nAverage Credit Limit by Card Status:")
print(average_limit_by_status)

print("\nAll 14 Card Visualization Files Updated.")
