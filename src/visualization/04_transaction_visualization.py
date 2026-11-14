
# BANKING & FINANCIAL ANALYTICS
# STEP 4.5.1: MONTHLY TRANSACTION VOLUME TREND

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# PROJECT DIRECTORY
PROJECT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

# TRANSACTION DATASET PATH
TRANSACTION_FILE = os.path.join(
    PROJECT_DIR,
    "dataset",
    "processed",
    "transactions.csv"
)

# OUTPUT DIRECTORY
OUTPUT_DIR = os.path.join(
    PROJECT_DIR,
    "reports",
    "figures",
    "transactions"
)

# CREATE OUTPUT DIRECTORY
os.makedirs(OUTPUT_DIR, exist_ok=True)

# LOAD TRANSACTION DATASET
transactions = pd.read_csv(TRANSACTION_FILE)

# VISUALIZATION THEME
sns.set_theme(style="whitegrid", palette="deep")

# CONVERT TRANSACTION DATE TO DATETIME
transactions["TransactionDate"] = pd.to_datetime(
    transactions["TransactionDate"],
    errors="coerce"
)

# EXTRACT YEAR AND MONTH
transactions["TransactionMonth"] = (
    transactions["TransactionDate"].dt.to_period("M")
)

# COUNT MONTHLY TRANSACTIONS
monthly_transaction_counts = (
    transactions.groupby("TransactionMonth")["TransactionID"]
    .count()
    .sort_index()
)

# DISPLAY RESULTS
print("\n========== MONTHLY TRANSACTION VOLUME TREND ==========")
print(monthly_transaction_counts)

# CREATE FIGURE
plt.figure(figsize=(15, 6))

# CREATE LINE CHART
plt.plot(
    monthly_transaction_counts.index.astype(str),
    monthly_transaction_counts.values,
    marker="o",
    linewidth=2
)

# ADD TITLE AND LABELS
plt.title("Monthly Transaction Volume Trend", fontsize=16)
plt.xlabel("Transaction Month", fontsize=12)
plt.ylabel("Number of Transactions", fontsize=12)

# ROTATE X-AXIS LABELS
plt.xticks(rotation=45, ha="right")

# ADD GRID
plt.grid(True, linestyle="--", alpha=0.5)

# ADJUST LAYOUT
plt.tight_layout()

# SAVE CHART
chart_path = os.path.join(
    OUTPUT_DIR,
    "01_monthly_transaction_volume_trend.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# DISPLAY CHART
plt.show()

print("\nChart saved successfully:", chart_path)







# STEP 4.5.2: MONTHLY TRANSACTION AMOUNT TREND

# Convert TransactionDate into datetime format
transactions["TransactionDate"] = pd.to_datetime(
    transactions["TransactionDate"],
    errors="coerce"
)

# Extract year and month
transactions["TransactionMonth"] = (
    transactions["TransactionDate"].dt.to_period("M")
)

# Calculate total transaction amount month-wise
monthly_transaction_amount = (
    transactions.groupby("TransactionMonth")["Amount"]
    .sum()
    .sort_index()
)

# Display results
print("\n========== MONTHLY TRANSACTION AMOUNT TREND ==========")
print(monthly_transaction_amount.round(2))

# Create figure
plt.figure(figsize=(15, 6))

# Create line chart
plt.plot(
    monthly_transaction_amount.index.astype(str),
    monthly_transaction_amount.values,
    marker="o",
    linewidth=2
)

# Add title and labels
plt.title("Monthly Transaction Amount Trend", fontsize=16)
plt.xlabel("Transaction Month", fontsize=12)
plt.ylabel("Total Transaction Amount", fontsize=12)

# Rotate X-axis labels
plt.xticks(rotation=45, ha="right")

# Add grid
plt.grid(True, linestyle="--", alpha=0.5)

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "02_monthly_transaction_amount_trend.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)







# STEP 4.5.3: TRANSACTION TYPE DISTRIBUTION

# Count transactions by type
transaction_type_counts = (
    transactions["TransactionType"]
    .value_counts()
)

# Display results
print("\n========== TRANSACTION TYPE DISTRIBUTION ==========")
print(transaction_type_counts)

# Create figure
plt.figure(figsize=(10, 6))

# Create count plot
ax = sns.countplot(
    data=transactions,
    x="TransactionType",
    order=transaction_type_counts.index
)

# Add count labels
for container in ax.containers:
    ax.bar_label(container)

# Add title and labels
plt.title("Transaction Type Distribution", fontsize=15)
plt.xlabel("Transaction Type", fontsize=12)
plt.ylabel("Number of Transactions", fontsize=12)

# Rotate X-axis labels
plt.xticks(rotation=15)

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "03_transaction_type_distribution.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)






# STEP 4.5.4: TRANSACTION TYPE PERCENTAGE

# Calculate transaction type percentages
transaction_type_percentage = (
    transactions["TransactionType"]
    .value_counts(normalize=True) * 100
)

# Display results
print("\n========== TRANSACTION TYPE PERCENTAGE ==========")
print(transaction_type_percentage.round(2))

# Create figure
plt.figure(figsize=(9, 7))

# Create donut chart
plt.pie(
    transaction_type_percentage.values,
    labels=transaction_type_percentage.index,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4, "edgecolor": "white"},
    pctdistance=0.75
)

# Add center text
plt.text(
    0,
    0,
    f"Total\n{len(transactions):,}",
    ha="center",
    va="center",
    fontsize=14,
    fontweight="bold"
)

# Add title
plt.title("Transaction Type Percentage Distribution", fontsize=15)

# Keep chart circular
plt.axis("equal")

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "04_transaction_type_percentage.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)







# STEP 4.5.5: TRANSACTION STATUS DISTRIBUTION

# Count transactions by status
transaction_status_counts = (
    transactions["TransactionStatus"]
    .value_counts()
)

# Display results
print("\n========== TRANSACTION STATUS DISTRIBUTION ==========")
print(transaction_status_counts)

# Create figure
plt.figure(figsize=(10, 6))

# Create count plot
ax = sns.countplot(
    data=transactions,
    x="TransactionStatus",
    order=transaction_status_counts.index
)

# Add count labels
for container in ax.containers:
    ax.bar_label(container)

# Add title and labels
plt.title("Transaction Status Distribution", fontsize=15)
plt.xlabel("Transaction Status", fontsize=12)
plt.ylabel("Number of Transactions", fontsize=12)

# Rotate labels
plt.xticks(rotation=15)

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "05_transaction_status_distribution.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)






# STEP 4.5.6: TRANSACTION STATUS PERCENTAGE

# Calculate transaction status percentages
transaction_status_percentage = (
    transactions["TransactionStatus"]
    .value_counts(normalize=True) * 100
)

# Display results
print("\n========== TRANSACTION STATUS PERCENTAGE ==========")
print(transaction_status_percentage.round(2))

# Create figure
plt.figure(figsize=(9, 7))

# Create donut chart
plt.pie(
    transaction_status_percentage.values,
    labels=transaction_status_percentage.index,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4, "edgecolor": "white"},
    pctdistance=0.75
)

# Add center text
plt.text(
    0,
    0,
    f"Total\n{len(transactions):,}",
    ha="center",
    va="center",
    fontsize=14,
    fontweight="bold"
)

# Add title
plt.title("Transaction Status Percentage Distribution", fontsize=15)

# Keep chart circular
plt.axis("equal")

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "06_transaction_status_percentage.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)





# STEP 4.5.8: TRANSACTION AMOUNT BY TRANSACTION TYPE

plt.figure(figsize=(12, 6))

sns.boxplot(
    data=transactions,
    x="TransactionType",
    y="Amount"
)

plt.title("Transaction Amount by Transaction Type")
plt.xlabel("Transaction Type")
plt.ylabel("Transaction Amount")
plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "08_transaction_amount_by_type.png"
    ),
    dpi=300
)

plt.show()
plt.close()






# STEP 4.5.9: AVERAGE TRANSACTION AMOUNT BY TYPE

avg_amount_by_type = (
    transactions.groupby("TransactionType")["Amount"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=avg_amount_by_type.index,
    y=avg_amount_by_type.values
)

plt.title("Average Transaction Amount by Type")
plt.xlabel("Transaction Type")
plt.ylabel("Average Transaction Amount")
plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "09_average_transaction_amount_by_type.png"
    ),
    dpi=300
)

plt.show()
plt.close()




# STEP 4.5.10: TRANSACTION CHANNEL DISTRIBUTION

plt.figure(figsize=(10, 6))

sns.countplot(
    data=transactions,
    x="Channel",
    order=transactions["Channel"].value_counts().index
)

plt.title("Transaction Channel Distribution")
plt.xlabel("Transaction Channel")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "10_transaction_channel_distribution.png"
    ),
    dpi=300
)

plt.show()
plt.close()






# STEP 4.5.11: TRANSACTION CHANNEL PERCENTAGE

channel_percentage = (
    transactions["Channel"]
    .value_counts(normalize=True) * 100
)

plt.figure(figsize=(8, 8))

plt.pie(
    channel_percentage.values,
    labels=channel_percentage.index,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4}
)

plt.title("Transaction Channel Percentage")

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "11_transaction_channel_percentage.png"
    ),
    dpi=300
)

plt.show()
plt.close()






# STEP 4.5.12: TRANSACTION TYPE VS TRANSACTION STATUS

type_status = pd.crosstab(
    transactions["TransactionType"],
    transactions["TransactionStatus"]
)

type_status.plot(
    kind="bar",
    stacked=True,
    figsize=(12, 6)
)

plt.title("Transaction Type vs Transaction Status")
plt.xlabel("Transaction Type")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=30)
plt.legend(title="Transaction Status")

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "12_transaction_type_vs_status.png"
    ),
    dpi=300
)

plt.show()
plt.close()






# STEP 4.5.13: YEAR-WISE TRANSACTION TREND

transactions["TransactionDate"] = pd.to_datetime(
    transactions["TransactionDate"]
)

transactions["TransactionYear"] = (
    transactions["TransactionDate"].dt.year
)

yearly_transactions = (
    transactions.groupby("TransactionYear")
    .size()
)

plt.figure(figsize=(10, 6))

sns.lineplot(
    x=yearly_transactions.index,
    y=yearly_transactions.values,
    marker="o",
    linewidth=2
)

plt.title("Year-wise Transaction Trend")
plt.xlabel("Year")
plt.ylabel("Number of Transactions")
plt.xticks(yearly_transactions.index)

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "13_yearly_transaction_trend.png"
    ),
    dpi=300
)

plt.show()
plt.close()







# STEP 4.5.14: TRANSACTION ANALYSIS DASHBOARD

fig, axes = plt.subplots(
    2,
    2,
    figsize=(16, 11)
)

# 1. Transaction Type Distribution

sns.countplot(
    data=transactions,
    x="TransactionType",
    ax=axes[0, 0]
)

axes[0, 0].set_title("Transaction Type Distribution")
axes[0, 0].set_xlabel("Transaction Type")
axes[0, 0].set_ylabel("Transaction Count")
axes[0, 0].tick_params(axis="x", rotation=25)


# 2. Transaction Status Distribution

sns.countplot(
    data=transactions,
    x="TransactionStatus",
    ax=axes[0, 1]
)

axes[0, 1].set_title("Transaction Status Distribution")
axes[0, 1].set_xlabel("Transaction Status")
axes[0, 1].set_ylabel("Transaction Count")
axes[0, 1].tick_params(axis="x", rotation=25)


# 3. Transaction Amount Distribution

sns.histplot(
    data=transactions,
    x="Amount",
    bins=30,
    kde=True,
    ax=axes[1, 0]
)

axes[1, 0].set_title("Transaction Amount Distribution")
axes[1, 0].set_xlabel("Transaction Amount")
axes[1, 0].set_ylabel("Frequency")


# 4. Transaction Channel Distribution

sns.countplot(
    data=transactions,
    x="Channel",
    ax=axes[1, 1],
    order=transactions["Channel"].value_counts().index
)

axes[1, 1].set_title("Transaction Channel Distribution")
axes[1, 1].set_xlabel("Transaction Channel")
axes[1, 1].set_ylabel("Transaction Count")
axes[1, 1].tick_params(axis="x", rotation=25)


# Dashboard Main Title

fig.suptitle(
    "Banking Transaction Analysis Dashboard",
    fontsize=18,
    fontweight="bold"
)

plt.tight_layout(rect=[0, 0, 1, 0.96])

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "14_transaction_analysis_dashboard.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()






# STEP 4.5.7: TRANSACTION AMOUNT DISTRIBUTION

plt.figure(figsize=(10, 6))

sns.histplot(
    data=transactions,
    x="Amount",
    bins=30,
    kde=True
)

plt.title("Transaction Amount Distribution")
plt.xlabel("Transaction Amount")
plt.ylabel("Number of Transactions")

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "07_transaction_amount_distribution.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

print("Transaction Amount Distribution Chart Saved Successfully.")
