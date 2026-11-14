
# BANKING & FINANCIAL ANALYTICS
# PHASE 4.3: ACCOUNT VISUALIZATION

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# PROJECT DIRECTORY

PROJECT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)


# ACCOUNT DATASET PATH

ACCOUNT_FILE = os.path.join(
    PROJECT_DIR,
    "dataset",
    "processed",
    "accounts.csv"
)


# OUTPUT DIRECTORY

OUTPUT_DIR = os.path.join(
    PROJECT_DIR,
    "reports",
    "figures",
    "accounts"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)


# LOAD ACCOUNT DATASET

accounts = pd.read_csv(ACCOUNT_FILE)




print("\n========== ACCOUNT DATASET COLUMNS ==========")
print(accounts.columns.tolist())

print("\n========== FIRST 5 ACCOUNT ROWS ==========")
print(accounts.head())

# VISUALIZATION THEME

sns.set_theme(
    style="whitegrid",
    palette="deep"
)


# STEP 4.3.1: ACCOUNT TYPE DISTRIBUTION

# CALCULATE ACCOUNT TYPE COUNTS

account_type_counts = accounts["AccountType"].value_counts()


# DISPLAY RESULTS

print("\n========== ACCOUNT TYPE DISTRIBUTION ==========")
print(account_type_counts)


# CREATE COUNT PLOT

plt.figure(figsize=(10, 6))

ax = sns.countplot(
    data=accounts,
    x="AccountType",
    hue="AccountType",
    order=account_type_counts.index,
    palette="Set2",
    legend=False
)


# ADD CHART TITLE AND LABELS

plt.title(
    "Account Type Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Account Type", fontsize=12)
plt.ylabel("Number of Accounts", fontsize=12)


# ADD VALUE LABELS

for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%d",
        padding=3
    )


# GRID AND LAYOUT

plt.grid(axis="y", alpha=0.3)
sns.despine()
plt.tight_layout()


# SAVE CHART

chart_path = os.path.join(
    OUTPUT_DIR,
    "01_account_type_distribution.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()


print("\nChart Saved:", chart_path)
print("Step 4.3.1 Completed!")









# STEP 4.3.2: ACCOUNT TYPE PERCENTAGE (DONUT CHART)

# CALCULATE ACCOUNT TYPE COUNTS

account_type_counts = accounts["AccountType"].value_counts()


# CALCULATE ACCOUNT TYPE PERCENTAGE

account_type_percentage = (
    account_type_counts / account_type_counts.sum()
) * 100


# DISPLAY RESULTS

print("\n========== ACCOUNT TYPE PERCENTAGE ==========")
print(account_type_percentage.round(2))


# CREATE DONUT CHART

plt.figure(figsize=(9, 7))

plt.pie(
    account_type_percentage,
    labels=account_type_percentage.index,
    autopct="%1.2f%%",
    startangle=90,
    pctdistance=0.80,
    wedgeprops={"width": 0.40, "edgecolor": "white"}
)


# CREATE CENTER CIRCLE

centre_circle = plt.Circle(
    (0, 0),
    0.60,
    fc="white"
)

fig = plt.gcf()
fig.gca().add_artist(centre_circle)


# ADD TITLE

plt.title(
    "Account Type Percentage Distribution",
    fontsize=16,
    fontweight="bold"
)


# SAVE CHART

chart_path = os.path.join(
    OUTPUT_DIR,
    "02_account_type_percentage.png"
)

plt.tight_layout()

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nChart Saved:", chart_path)
print("Step 4.3.2 Completed!")












# STEP 4.3.3: ACCOUNT STATUS DISTRIBUTION

# CALCULATE ACCOUNT STATUS COUNTS

account_status_counts = accounts["AccountStatus"].value_counts()


# DISPLAY RESULTS

print("\n========== ACCOUNT STATUS DISTRIBUTION ==========")
print(account_status_counts)


# CREATE COUNT PLOT

plt.figure(figsize=(10, 6))

ax = sns.countplot(
    data=accounts,
    x="AccountStatus",
    hue="AccountStatus",
    order=account_status_counts.index,
    palette="Set2",
    legend=False
)


# ADD TITLE AND LABELS

plt.title(
    "Account Status Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Account Status", fontsize=12)
plt.ylabel("Number of Accounts", fontsize=12)


# ADD VALUE LABELS

for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%d",
        padding=3
    )


# GRID AND LAYOUT

plt.grid(axis="y", alpha=0.3)
sns.despine()
plt.tight_layout()


# SAVE CHART

chart_path = os.path.join(
    OUTPUT_DIR,
    "03_account_status_distribution.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nChart Saved:", chart_path)
print("Step 4.3.3 Completed!")








# STEP 4.3.4: ACCOUNT STATUS PERCENTAGE (PIE CHART)

# CALCULATE ACCOUNT STATUS COUNTS

account_status_counts = accounts["AccountStatus"].value_counts()


# CALCULATE STATUS PERCENTAGE

account_status_percentage = (
    account_status_counts / account_status_counts.sum()
) * 100


# DISPLAY RESULTS

print("\n========== ACCOUNT STATUS PERCENTAGE ==========")
print(account_status_percentage.round(2))


# CREATE PIE CHART

plt.figure(figsize=(9, 7))

plt.pie(
    account_status_percentage,
    labels=account_status_percentage.index,
    autopct="%1.2f%%",
    startangle=90,
    shadow=False,
    explode=[0.03] * len(account_status_percentage),
    wedgeprops={"edgecolor": "white"}
)


# ADD TITLE

plt.title(
    "Account Status Percentage Distribution",
    fontsize=16,
    fontweight="bold"
)


# KEEP PIE CHART CIRCULAR

plt.axis("equal")


# SAVE CHART

chart_path = os.path.join(
    OUTPUT_DIR,
    "04_account_status_percentage.png"
)

plt.tight_layout()

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nChart Saved:", chart_path)
print("Step 4.3.4 Completed!")








# STEP 4.3.5: ACCOUNT BALANCE DISTRIBUTION (HISTOGRAM)

# CALCULATE BALANCE STATISTICS

average_balance = accounts["CurrentBalance"].mean()

median_balance = accounts["CurrentBalance"].median()

minimum_balance = accounts["CurrentBalance"].min()

maximum_balance = accounts["CurrentBalance"].max()


# DISPLAY RESULTS

print("\n========== ACCOUNT BALANCE STATISTICS ==========")

print(f"Average Balance: ₹{average_balance:,.2f}")
print(f"Median Balance: ₹{median_balance:,.2f}")
print(f"Minimum Balance: ₹{minimum_balance:,.2f}")
print(f"Maximum Balance: ₹{maximum_balance:,.2f}")


# CREATE HISTOGRAM

plt.figure(figsize=(12, 7))

sns.histplot(
    data=accounts,
    x="CurrentBalance",
    bins=30,
    kde=True,
    color="steelblue"
)


# ADD AVERAGE BALANCE LINE

plt.axvline(
    average_balance,
    color="red",
    linestyle="--",
    linewidth=2,
    label=f"Average: ₹{average_balance:,.0f}"
)


# ADD MEDIAN BALANCE LINE

plt.axvline(
    median_balance,
    color="green",
    linestyle=":",
    linewidth=2,
    label=f"Median: ₹{median_balance:,.0f}"
)


# ADD TITLE AND LABELS

plt.title(
    "Account Balance Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Current Account Balance (₹)", fontsize=12)
plt.ylabel("Number of Accounts", fontsize=12)

plt.legend()
plt.grid(axis="y", alpha=0.3)
sns.despine()
plt.tight_layout()


# SAVE CHART

chart_path = os.path.join(
    OUTPUT_DIR,
    "05_account_balance_distribution.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nChart Saved:", chart_path)
print("Step 4.3.5 Completed!")







# STEP 4.3.6: ACCOUNT BALANCE BY ACCOUNT TYPE (BOXPLOT)

# CALCULATE MEDIAN BALANCE BY ACCOUNT TYPE

median_balance_by_type = (
    accounts.groupby("AccountType")["CurrentBalance"]
    .median()
    .sort_values(ascending=False)
)


# DISPLAY RESULTS

print("\n========== MEDIAN BALANCE BY ACCOUNT TYPE ==========")
print(median_balance_by_type.round(2))


# CREATE BOXPLOT

plt.figure(figsize=(12, 7))

ax = sns.boxplot(
    data=accounts,
    x="AccountType",
    y="CurrentBalance",
    hue="AccountType",
    palette="Set2",
    legend=False
)


# ADD TITLE AND LABELS

plt.title(
    "Account Balance by Account Type",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Account Type", fontsize=12)
plt.ylabel("Current Balance (₹)", fontsize=12)


# GRID AND LAYOUT

plt.grid(axis="y", alpha=0.3)
sns.despine()
plt.tight_layout()


# SAVE CHART

chart_path = os.path.join(
    OUTPUT_DIR,
    "06_account_balance_by_account_type.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nChart Saved:", chart_path)
print("Step 4.3.6 Completed!")







# STEP 4.3.7: AVERAGE BALANCE BY ACCOUNT TYPE

# CALCULATE AVERAGE BALANCE

average_balance_by_type = (
    accounts.groupby("AccountType")["CurrentBalance"]
    .mean()
    .sort_values(ascending=False)
)


# DISPLAY RESULTS

print("\n========== AVERAGE BALANCE BY ACCOUNT TYPE ==========")

print(average_balance_by_type.round(2))


# CREATE BAR CHART

plt.figure(figsize=(11, 7))

ax = sns.barplot(
    x=average_balance_by_type.index,
    y=average_balance_by_type.values,
    hue=average_balance_by_type.index,
    palette="viridis",
    legend=False
)


# ADD VALUE LABELS

for container in ax.containers:
    ax.bar_label(
        container,
        fmt="₹%.2f",
        padding=4
    )


# ADD TITLE AND LABELS

plt.title(
    "Average Balance by Account Type",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Account Type", fontsize=12)
plt.ylabel("Average Balance (₹)", fontsize=12)


# GRID AND LAYOUT

plt.grid(axis="y", alpha=0.3)
sns.despine()
plt.tight_layout()


# SAVE CHART

chart_path = os.path.join(
    OUTPUT_DIR,
    "07_average_balance_by_account_type.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nChart Saved:", chart_path)
print("Step 4.3.7 Completed!")







# STEP 4.3.8: ACCOUNT STATUS VS ACCOUNT TYPE (STACKED BAR)

# CREATE CROSS TABULATION

account_status_type = pd.crosstab(
    accounts["AccountType"],
    accounts["AccountStatus"]
)


# DISPLAY RESULTS

print("\n========== ACCOUNT STATUS VS ACCOUNT TYPE ==========")
print(account_status_type)


# CREATE STACKED BAR CHART

ax = account_status_type.plot(
    kind="bar",
    stacked=True,
    figsize=(12, 7),
    colormap="Set2",
    width=0.7
)


# ADD TITLE AND LABELS

plt.title(
    "Account Status vs Account Type",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Account Type", fontsize=12)
plt.ylabel("Number of Accounts", fontsize=12)


# LEGEND

plt.legend(
    title="Account Status",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)


# GRID AND LAYOUT

plt.grid(axis="y", alpha=0.3)
sns.despine()
plt.tight_layout()


# SAVE CHART

chart_path = os.path.join(
    OUTPUT_DIR,
    "08_account_status_vs_account_type.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nChart Saved:", chart_path)
print("Step 4.3.8 Completed!")



# STEP 4.3.9: BRANCH-WISE ACCOUNT DISTRIBUTION

# Count accounts for each branch
branch_account_counts = (
    accounts["BranchID"]
    .value_counts()
    .head(15)
    .sort_values(ascending=True)
)

# Display branch-wise account counts
print("\n========== TOP 15 BRANCHES BY ACCOUNT COUNT ==========")
print(branch_account_counts.sort_values(ascending=False))

# Create horizontal bar chart
plt.figure(figsize=(12, 7))

ax = sns.barplot(
    x=branch_account_counts.values,
    y=branch_account_counts.index.astype(str),
    hue=branch_account_counts.index.astype(str),
    palette="viridis",
    legend=False
)

# Add chart title and labels
plt.title(
    "Top 15 Branches by Number of Accounts",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Accounts", fontsize=12)
plt.ylabel("Branch ID", fontsize=12)

# Add count labels
for container in ax.containers:
    ax.bar_label(container, padding=3)

plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "09_branch_wise_account_distribution.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")

plt.show()
plt.close()

print("\nChart saved:", chart_path)






# STEP 4.3.9: BRANCH-WISE ACCOUNT DISTRIBUTION

# Count accounts for each branch
branch_account_counts = (
    accounts["BranchID"]
    .value_counts()
    .head(15)
    .sort_values(ascending=True)
)

# Display branch-wise account counts
print("\n========== TOP 15 BRANCHES BY ACCOUNT COUNT ==========")
print(branch_account_counts.sort_values(ascending=False))

# Create figure
plt.figure(figsize=(12, 7))

# Create horizontal bar chart
plt.barh(
    branch_account_counts.index.astype(str),
    branch_account_counts.values
)

# Add chart title and labels
plt.title("Top 15 Branches by Account Count", fontsize=15)
plt.xlabel("Number of Accounts", fontsize=12)
plt.ylabel("Branch ID", fontsize=12)

# Add values at the end of bars
for index, value in enumerate(branch_account_counts.values):
    plt.text(value, index, f" {value}", va="center")

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "09_branch_wise_account_distribution.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)








# STEP 4.3.10: ACCOUNT OPENING YEAR TREND

# Convert OpeningDate into datetime format
accounts["OpeningDate"] = pd.to_datetime(
    accounts["OpeningDate"],
    errors="coerce"
)

# Extract year from OpeningDate
accounts["OpeningYear"] = accounts["OpeningDate"].dt.year

# Count accounts opened in each year
yearly_account_counts = (
    accounts["OpeningYear"]
    .value_counts()
    .sort_index()
)

# Display yearly account counts
print("\n========== YEAR-WISE ACCOUNT OPENING TREND ==========")
print(yearly_account_counts)

# Create figure
plt.figure(figsize=(12, 6))

# Create line chart
plt.plot(
    yearly_account_counts.index,
    yearly_account_counts.values,
    marker="o",
    linewidth=2
)

# Add chart title and labels
plt.title("Year-wise Account Opening Trend", fontsize=15)
plt.xlabel("Opening Year", fontsize=12)
plt.ylabel("Number of Accounts Opened", fontsize=12)

# Display year labels as integers
plt.xticks(yearly_account_counts.index)

# Add grid
plt.grid(True, linestyle="--", alpha=0.5)

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "10_account_opening_year_trend.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)








# STEP 4.3.11: MONTHLY ACCOUNT OPENING TREND

# Ensure OpeningDate is in datetime format
accounts["OpeningDate"] = pd.to_datetime(
    accounts["OpeningDate"],
    errors="coerce"
)

# Extract year and month
accounts["OpeningMonth"] = (
    accounts["OpeningDate"].dt.to_period("M")
)

# Count accounts opened in each month
monthly_account_counts = (
    accounts["OpeningMonth"]
    .value_counts()
    .sort_index()
)

# Display monthly account counts
print("\n========== MONTHLY ACCOUNT OPENING TREND ==========")
print(monthly_account_counts)

# Create figure
plt.figure(figsize=(15, 6))

# Create line chart
plt.plot(
    monthly_account_counts.index.astype(str),
    monthly_account_counts.values,
    marker="o",
    linewidth=2
)

# Add chart title and labels
plt.title("Monthly Account Opening Trend", fontsize=15)
plt.xlabel("Opening Month", fontsize=12)
plt.ylabel("Number of Accounts Opened", fontsize=12)

# Rotate X-axis labels
plt.xticks(rotation=45, ha="right")

# Add grid
plt.grid(True, linestyle="--", alpha=0.5)

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "11_monthly_account_opening_trend.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)





# STEP 4.3.12: ACCOUNT ANALYSIS DASHBOARD

# Create 2x2 dashboard
fig, axes = plt.subplots(2, 2, figsize=(16, 11))

# ----------------------------------
# CHART 1: ACCOUNT TYPE DISTRIBUTION
# ----------------------------------

account_type_counts = accounts["AccountType"].value_counts()

sns.barplot(
    x=account_type_counts.index,
    y=account_type_counts.values,
    ax=axes[0, 0]
)

axes[0, 0].set_title("Account Type Distribution")
axes[0, 0].set_xlabel("Account Type")
axes[0, 0].set_ylabel("Number of Accounts")

# ----------------------------------
# CHART 2: ACCOUNT STATUS DISTRIBUTION
# ----------------------------------

account_status_counts = accounts["AccountStatus"].value_counts()

sns.barplot(
    x=account_status_counts.index,
    y=account_status_counts.values,
    ax=axes[0, 1]
)

axes[0, 1].set_title("Account Status Distribution")
axes[0, 1].set_xlabel("Account Status")
axes[0, 1].set_ylabel("Number of Accounts")

# ----------------------------------
# CHART 3: ACCOUNT BALANCE DISTRIBUTION
# ----------------------------------

sns.histplot(
    data=accounts,
    x="CurrentBalance",
    bins=30,
    kde=True,
    ax=axes[1, 0]
)

axes[1, 0].set_title("Account Balance Distribution")
axes[1, 0].set_xlabel("Current Balance")
axes[1, 0].set_ylabel("Frequency")

# ----------------------------------
# CHART 4: AVERAGE BALANCE BY ACCOUNT TYPE
# ----------------------------------

average_balance = (
    accounts.groupby("AccountType")["CurrentBalance"]
    .mean()
    .sort_values(ascending=False)
)

sns.barplot(
    x=average_balance.index,
    y=average_balance.values,
    ax=axes[1, 1]
)

axes[1, 1].set_title("Average Balance by Account Type")
axes[1, 1].set_xlabel("Account Type")
axes[1, 1].set_ylabel("Average Balance")

# ----------------------------------
# MAIN DASHBOARD TITLE
# ----------------------------------

fig.suptitle(
    "Banking Account Analysis Dashboard",
    fontsize=18,
    fontweight="bold"
)

# Adjust dashboard spacing
plt.tight_layout(rect=[0, 0, 1, 0.96])

# Save dashboard
chart_path = os.path.join(
    OUTPUT_DIR,
    "12_account_analysis_dashboard.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display dashboard
plt.show()

print("\nAccount Analysis Dashboard saved successfully:", chart_path)
