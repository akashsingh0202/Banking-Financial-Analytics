
# STEP 4.2.1: CUSTOMER GENDER DISTRIBUTION

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# PROJECT DIRECTORY
PROJECT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

# DATASET PATH
CUSTOMER_FILE = os.path.join(
    PROJECT_DIR,
    "dataset",
    "processed",
    "customers.csv"
)

# OUTPUT DIRECTORY
OUTPUT_DIR = os.path.join(
    PROJECT_DIR,
    "reports",
    "figures",
    "customers"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

# LOAD CUSTOMER DATA
customers = pd.read_csv(CUSTOMER_FILE)


print("\n========== CUSTOMER DATASET COLUMNS ==========")
print(customers.columns.tolist())

# GENDER DISTRIBUTION
gender_counts = customers["Gender"].value_counts()

print("\n========== CUSTOMER GENDER DISTRIBUTION ==========")
print(gender_counts)

# CREATE COUNT PLOT
plt.figure(figsize=(10, 6))

ax = sns.countplot(
    data=customers,
    x="Gender",
    hue="Gender",
    palette="Set2",
    legend=False
)

# ADD CHART TITLE AND LABELS
plt.title(
    "Customer Gender Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Gender", fontsize=12)
plt.ylabel("Number of Customers", fontsize=12)

# ADD VALUE LABELS ABOVE BARS
for container in ax.containers:
    ax.bar_label(container, fmt="%d", padding=5)

# ADD GRID
plt.grid(axis="y", linestyle="--", alpha=0.4)

# REMOVE TOP AND RIGHT BORDERS
sns.despine()

# ADJUST LAYOUT
plt.tight_layout()

# SAVE CHART
chart_path = os.path.join(
    OUTPUT_DIR,
    "01_customer_gender_distribution.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# DISPLAY CHART
plt.show()

print("\nChart saved successfully:", chart_path)





# STEP 4.2.2: CUSTOMER GENDER PERCENTAGE

# CALCULATE GENDER COUNTS
gender_counts = customers["Gender"].value_counts()

# CALCULATE GENDER PERCENTAGES
gender_percentage = (
    gender_counts / gender_counts.sum()
) * 100

print("\n========== CUSTOMER GENDER PERCENTAGE ==========")
print(gender_percentage.round(2))

# CREATE DONUT CHART
plt.figure(figsize=(8, 8))

plt.pie(
    gender_counts,
    labels=gender_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    pctdistance=0.80,
    colors=sns.color_palette("Set2", len(gender_counts)),
    wedgeprops={"width": 0.4, "edgecolor": "white"}
)

# ADD CENTER CIRCLE
centre_circle = plt.Circle(
    (0, 0),
    0.60,
    color="white"
)

plt.gca().add_artist(centre_circle)

# ADD CHART TITLE
plt.title(
    "Customer Gender Percentage Distribution",
    fontsize=16,
    fontweight="bold"
)

# KEEP CHART CIRCULAR
plt.axis("equal")

# ADJUST LAYOUT
plt.tight_layout()

# SAVE DONUT CHART
chart_path = os.path.join(
    OUTPUT_DIR,
    "02_customer_gender_percentage.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# DISPLAY CHART
plt.show()

print("\nChart saved successfully:", chart_path)







# STEP 4.2.3: CUSTOMER AGE DISTRIBUTION

# CALCULATE AGE STATISTICS
average_age = customers["Age"].mean()
median_age = customers["Age"].median()
minimum_age = customers["Age"].min()
maximum_age = customers["Age"].max()

print("\n========== CUSTOMER AGE DISTRIBUTION ==========")
print("Average Customer Age:", round(average_age, 2))
print("Median Customer Age:", median_age)
print("Minimum Customer Age:", minimum_age)
print("Maximum Customer Age:", maximum_age)

# CREATE HISTOGRAM
plt.figure(figsize=(10, 6))

ax = sns.histplot(
    data=customers,
    x="Age",
    bins=20,
    kde=True,
    color="steelblue"
)

# ADD AVERAGE AGE LINE
plt.axvline(
    average_age,
    color="red",
    linestyle="--",
    linewidth=2,
    label=f"Average Age: {average_age:.1f}"
)

# ADD MEDIAN AGE LINE
plt.axvline(
    median_age,
    color="green",
    linestyle=":",
    linewidth=2,
    label=f"Median Age: {median_age:.1f}"
)

# ADD CHART TITLE AND LABELS
plt.title(
    "Customer Age Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Customer Age", fontsize=12)
plt.ylabel("Number of Customers", fontsize=12)

# DISPLAY LEGEND
plt.legend()

# ADD GRID
plt.grid(axis="y", linestyle="--", alpha=0.4)

# REMOVE TOP AND RIGHT BORDERS
sns.despine()

# ADJUST LAYOUT
plt.tight_layout()

# SAVE HISTOGRAM
chart_path = os.path.join(
    OUTPUT_DIR,
    "03_customer_age_distribution.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# DISPLAY CHART
plt.show()

print("\nChart saved successfully:", chart_path)







# STEP 4.2.4: CUSTOMER AGE GROUP DISTRIBUTION

# DEFINE AGE GROUPS
age_bins = [17, 25, 35, 45, 55, 65, 75]

age_labels = [
    "18-25",
    "26-35",
    "36-45",
    "46-55",
    "56-65",
    "66-75"
]

# CREATE AGE GROUP COLUMN
customers["AgeGroup"] = pd.cut(
    customers["Age"],
    bins=age_bins,
    labels=age_labels,
    include_lowest=True
)

# CALCULATE AGE GROUP COUNTS
age_group_counts = customers["AgeGroup"].value_counts(
    sort=False
)

print("\n========== CUSTOMER AGE GROUP DISTRIBUTION ==========")
print(age_group_counts)

# CREATE BAR CHART
plt.figure(figsize=(10, 6))

ax = sns.countplot(
    data=customers,
    x="AgeGroup",
    hue="AgeGroup",
    order=age_labels,
    palette="Set2",
    legend=False
)

# ADD VALUE LABELS ABOVE BARS
for container in ax.containers:
    ax.bar_label(container, fmt="%d", padding=5)

# ADD CHART TITLE AND LABELS
plt.title(
    "Customer Age Group Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Age Groups (Years)", fontsize=12)
plt.ylabel("Number of Customers", fontsize=12)

# ADD GRID
plt.grid(axis="y", linestyle="--", alpha=0.4)

# REMOVE TOP AND RIGHT BORDERS
sns.despine()

# ADJUST LAYOUT
plt.tight_layout()

# SAVE BAR CHART
chart_path = os.path.join(
    OUTPUT_DIR,
    "04_customer_age_group_distribution.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# DISPLAY CHART
plt.show()

print("\nChart saved successfully:", chart_path)








# STEP 4.2.5: CUSTOMER SEGMENT DISTRIBUTION

# CALCULATE CUSTOMER SEGMENT COUNTS
segment_counts = customers["CustomerSegment"].value_counts()

print("\n========== CUSTOMER SEGMENT DISTRIBUTION ==========")
print(segment_counts)

# CREATE COUNT PLOT
plt.figure(figsize=(10, 6))

ax = sns.countplot(
    data=customers,
    x="CustomerSegment",
    hue="CustomerSegment",
    order=segment_counts.index,
    palette="Set2",
    legend=False
)

# ADD VALUE LABELS ABOVE BARS
for container in ax.containers:
    ax.bar_label(container, fmt="%d", padding=5)

# ADD CHART TITLE AND LABELS
plt.title(
    "Customer Segment Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Customer Segment", fontsize=12)
plt.ylabel("Number of Customers", fontsize=12)

# ADD GRID
plt.grid(axis="y", linestyle="--", alpha=0.4)

# REMOVE TOP AND RIGHT BORDERS
sns.despine()

# ADJUST LAYOUT
plt.tight_layout()

# SAVE CHART
chart_path = os.path.join(
    OUTPUT_DIR,
    "05_customer_segment_distribution.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# DISPLAY CHART
plt.show()

print("\nChart saved successfully:", chart_path)








# STEP 4.2.6: CUSTOMER SEGMENT PERCENTAGE

# CALCULATE CUSTOMER SEGMENT COUNTS
segment_counts = customers["CustomerSegment"].value_counts()

# CALCULATE SEGMENT PERCENTAGES
segment_percentage = (
    segment_counts / segment_counts.sum()
) * 100

print("\n========== CUSTOMER SEGMENT PERCENTAGE ==========")
print(segment_percentage.round(2))

# CREATE DONUT CHART
plt.figure(figsize=(8, 8))

plt.pie(
    segment_counts,
    labels=segment_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    pctdistance=0.80,
    colors=sns.color_palette("Set2", len(segment_counts)),
    wedgeprops={"width": 0.4, "edgecolor": "white"}
)

# ADD CENTER CIRCLE
centre_circle = plt.Circle(
    (0, 0),
    0.60,
    color="white"
)

plt.gca().add_artist(centre_circle)

# ADD CHART TITLE
plt.title(
    "Customer Segment Percentage Distribution",
    fontsize=16,
    fontweight="bold"
)

# KEEP CHART CIRCULAR
plt.axis("equal")

# ADJUST LAYOUT
plt.tight_layout()

# SAVE DONUT CHART
chart_path = os.path.join(
    OUTPUT_DIR,
    "06_customer_segment_percentage.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# DISPLAY CHART
plt.show()

print("\nChart saved successfully:", chart_path)









# STEP 4.2.7: STATE-WISE CUSTOMER DISTRIBUTION

# CALCULATE STATE-WISE CUSTOMER COUNTS
state_counts = (
    customers["State"]
    .value_counts()
    .sort_values(ascending=False)
)

print("\n========== STATE-WISE CUSTOMER DISTRIBUTION ==========")
print(state_counts)

# CREATE HORIZONTAL BAR CHART
plt.figure(figsize=(12, 8))

ax = sns.barplot(
    x=state_counts.values,
    y=state_counts.index,
    hue=state_counts.index,
    palette="viridis",
    legend=False
)

# ADD VALUE LABELS
for container in ax.containers:
    ax.bar_label(container, fmt="%d", padding=5)

# ADD CHART TITLE AND LABELS
plt.title(
    "State-wise Customer Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Customers", fontsize=12)
plt.ylabel("State", fontsize=12)

# ADD GRID
plt.grid(axis="x", linestyle="--", alpha=0.4)

# REMOVE TOP AND RIGHT BORDERS
sns.despine()

# ADJUST LAYOUT
plt.tight_layout()

# SAVE CHART
chart_path = os.path.join(
    OUTPUT_DIR,
    "07_state_wise_customer_distribution.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# DISPLAY CHART
plt.show()

print("\nChart saved successfully:", chart_path)







# STEP 4.2.8: TOP 10 CITIES BY CUSTOMER COUNT

# CALCULATE CITY-WISE CUSTOMER COUNTS
city_counts = (
    customers["City"]
    .value_counts()
    .head(10)
    .sort_values(ascending=False)
)

print("\n========== TOP 10 CITIES BY CUSTOMER COUNT ==========")
print(city_counts)

# CREATE HORIZONTAL BAR CHART
plt.figure(figsize=(12, 7))

ax = sns.barplot(
    x=city_counts.values,
    y=city_counts.index,
    hue=city_counts.index,
    palette="mako",
    legend=False
)

# ADD VALUE LABELS
for container in ax.containers:
    ax.bar_label(container, fmt="%d", padding=5)

# ADD CHART TITLE AND LABELS
plt.title(
    "Top 10 Cities by Customer Count",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Customers", fontsize=12)
plt.ylabel("City", fontsize=12)

# ADD GRID
plt.grid(axis="x", linestyle="--", alpha=0.4)

# REMOVE TOP AND RIGHT BORDERS
sns.despine()

# ADJUST LAYOUT
plt.tight_layout()

# SAVE CHART
chart_path = os.path.join(
    OUTPUT_DIR,
    "08_top_10_cities_by_customer_count.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# DISPLAY CHART
plt.show()

print("\nChart saved successfully:", chart_path)









# STEP 4.2.9: AGE GROUP VS GENDER

# CALCULATE AGE GROUP AND GENDER COUNTS
age_gender_counts = pd.crosstab(
    customers["AgeGroup"],
    customers["Gender"]
)

print("\n========== AGE GROUP VS GENDER ==========")
print(age_gender_counts)

# CREATE GROUPED BAR CHART
plt.figure(figsize=(11, 6))

ax = sns.countplot(
    data=customers,
    x="AgeGroup",
    hue="Gender",
    order=age_labels,
    palette="Set2"
)

# ADD VALUE LABELS
for container in ax.containers:
    ax.bar_label(container, fmt="%d", padding=3)

# ADD CHART TITLE AND LABELS
plt.title(
    "Customer Age Group vs Gender Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Age Groups (Years)", fontsize=12)
plt.ylabel("Number of Customers", fontsize=12)

# DISPLAY LEGEND
plt.legend(title="Gender")

# ADD GRID
plt.grid(axis="y", linestyle="--", alpha=0.4)

# REMOVE TOP AND RIGHT BORDERS
sns.despine()

# ADJUST LAYOUT
plt.tight_layout()

# SAVE CHART
chart_path = os.path.join(
    OUTPUT_DIR,
    "09_age_group_vs_gender.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# DISPLAY CHART
plt.show()

print("\nChart saved successfully:", chart_path)









# STEP 4.2.10: AGE GROUP VS CUSTOMER SEGMENT

# CALCULATE AGE GROUP AND CUSTOMER SEGMENT COUNTS
age_segment_counts = pd.crosstab(
    customers["AgeGroup"],
    customers["CustomerSegment"]
)

print("\n========== AGE GROUP VS CUSTOMER SEGMENT ==========")
print(age_segment_counts)

# CREATE STACKED BAR CHART
ax = age_segment_counts.plot(
    kind="bar",
    stacked=True,
    figsize=(12, 7),
    colormap="Set2",
    width=0.7
)

# ADD CHART TITLE AND LABELS
plt.title(
    "Customer Age Group vs Customer Segment",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Age Groups (Years)", fontsize=12)
plt.ylabel("Number of Customers", fontsize=12)

# DISPLAY LEGEND
plt.legend(
    title="Customer Segment",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

# ADD GRID
plt.grid(axis="y", linestyle="--", alpha=0.4)

# REMOVE TOP AND RIGHT BORDERS
sns.despine()

# ADJUST LAYOUT
plt.tight_layout()

# SAVE CHART
chart_path = os.path.join(
    OUTPUT_DIR,
    "10_age_group_vs_customer_segment.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# DISPLAY CHART
plt.show()

print("\nChart saved successfully:", chart_path)








# STEP 4.2.11: YEAR-WISE CUSTOMER JOINING TREND

# CONVERT JOINDATE INTO DATETIME
customers["JoinDate"] = pd.to_datetime(
    customers["JoinDate"],
    errors="coerce"
)

# EXTRACT JOINING YEAR
customers["JoinYear"] = customers["JoinDate"].dt.year

# CALCULATE YEAR-WISE CUSTOMER JOININGS
yearly_joinings = (
    customers.groupby("JoinYear")
    .size()
    .sort_index()
)

# DISPLAY RESULTS
print("\n========== YEAR-WISE CUSTOMER JOINING TREND ==========")
print(yearly_joinings)

# CREATE LINE CHART
plt.figure(figsize=(12, 6))

sns.lineplot(
    x=yearly_joinings.index,
    y=yearly_joinings.values,
    marker="o",
    linewidth=2.5
)

# ADD DATA LABELS
for x, y in zip(yearly_joinings.index, yearly_joinings.values):
    plt.text(x, y, str(y), ha="center", va="bottom")

plt.title("Year-wise Customer Joining Trend", fontsize=16, fontweight="bold")
plt.xlabel("Joining Year")
plt.ylabel("Number of Customers")
plt.xticks(yearly_joinings.index, rotation=45)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

# SAVE CHART
chart_path = os.path.join(
    OUTPUT_DIR,
    "11_year_wise_customer_joining_trend.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")
plt.show()

print("Chart Saved:", chart_path)








# STEP 4.2.12: MONTHLY CUSTOMER JOINING TREND

# EXTRACT JOINING MONTH
customers["JoinMonth"] = customers["JoinDate"].dt.to_period("M")

# CALCULATE MONTH-WISE CUSTOMER JOININGS
monthly_joinings = (
    customers.groupby("JoinMonth")
    .size()
    .sort_index()
)

# DISPLAY RESULTS
print("\n========== MONTHLY CUSTOMER JOINING TREND ==========")
print(monthly_joinings)

# CREATE LINE CHART
plt.figure(figsize=(15, 6))

sns.lineplot(
    x=range(len(monthly_joinings)),
    y=monthly_joinings.values,
    marker="o",
    linewidth=2
)

# FORMAT X-AXIS LABELS
month_labels = monthly_joinings.index.astype(str)

plt.xticks(
    ticks=range(len(monthly_joinings)),
    labels=month_labels,
    rotation=90
)

plt.title("Monthly Customer Joining Trend", fontsize=16, fontweight="bold")
plt.xlabel("Joining Month")
plt.ylabel("Number of Customers")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

# SAVE CHART
chart_path = os.path.join(
    OUTPUT_DIR,
    "12_monthly_customer_joining_trend.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")
plt.show()

print("Chart Saved:", chart_path)







# STEP 4.2.13: CUSTOMER ANALYSIS DASHBOARD

# CALCULATE REQUIRED METRICS

gender_counts = customers["Gender"].value_counts()

segment_counts = customers["CustomerSegment"].value_counts()

top_states = (
    customers["State"]
    .value_counts()
    .head(10)
    .sort_values(ascending=True)
)


# CREATE DASHBOARD WITH 4 SUBPLOTS

fig, axes = plt.subplots(
    2, 2,
    figsize=(16, 11)
)


# 1. GENDER DISTRIBUTION

sns.barplot(
    x=gender_counts.index,
    y=gender_counts.values,
    hue=gender_counts.index,
    palette="Set2",
    legend=False,
    ax=axes[0, 0]
)

axes[0, 0].set_title(
    "Customer Gender Distribution",
    fontsize=14,
    fontweight="bold"
)

axes[0, 0].set_xlabel("Gender")
axes[0, 0].set_ylabel("Number of Customers")

for container in axes[0, 0].containers:
    axes[0, 0].bar_label(container, padding=3)


# 2. AGE DISTRIBUTION

sns.histplot(
    data=customers,
    x="Age",
    bins=20,
    kde=True,
    color="steelblue",
    ax=axes[0, 1]
)

axes[0, 1].set_title(
    "Customer Age Distribution",
    fontsize=14,
    fontweight="bold"
)

axes[0, 1].set_xlabel("Customer Age")
axes[0, 1].set_ylabel("Number of Customers")


# 3. CUSTOMER SEGMENT DISTRIBUTION

sns.barplot(
    x=segment_counts.index,
    y=segment_counts.values,
    hue=segment_counts.index,
    palette="pastel",
    legend=False,
    ax=axes[1, 0]
)

axes[1, 0].set_title(
    "Customer Segment Distribution",
    fontsize=14,
    fontweight="bold"
)

axes[1, 0].set_xlabel("Customer Segment")
axes[1, 0].set_ylabel("Number of Customers")

for container in axes[1, 0].containers:
    axes[1, 0].bar_label(container, padding=3)


# 4. TOP 10 STATES BY CUSTOMER COUNT

sns.barplot(
    x=top_states.values,
    y=top_states.index,
    hue=top_states.index,
    palette="viridis",
    legend=False,
    ax=axes[1, 1]
)

axes[1, 1].set_title(
    "Top 10 States by Customer Count",
    fontsize=14,
    fontweight="bold"
)

axes[1, 1].set_xlabel("Number of Customers")
axes[1, 1].set_ylabel("State")

for container in axes[1, 1].containers:
    axes[1, 1].bar_label(container, padding=3)


# MAIN DASHBOARD TITLE

fig.suptitle(
    "Banking Customer Analysis Dashboard",
    fontsize=20,
    fontweight="bold"
)

# ADJUST DASHBOARD SPACING

fig.tight_layout(rect=[0, 0, 1, 0.96])


# SAVE DASHBOARD

chart_path = os.path.join(
    OUTPUT_DIR,
    "13_customer_analysis_dashboard.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n========== CUSTOMER DASHBOARD ==========")
print("Dashboard Saved:", chart_path)
print("Customer Analysis Visualization Completed!")





# STEP 4.2.4: AGE GROUP DISTRIBUTION

plt.figure(figsize=(10, 6))

sns.countplot(
    data=customers,
    x="AgeGroup",
    order=customers["AgeGroup"].value_counts().index
)

plt.title("Customer Age Group Distribution")
plt.xlabel("Age Group")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "04_age_group_distribution.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

print("Age Group Distribution Chart Saved Successfully.")
