
# BANKING & FINANCIAL ANALYTICS
# STEP 4.4.1: REGION-WISE BRANCH DISTRIBUTION

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# PROJECT DIRECTORY
PROJECT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

# BRANCH DATASET PATH
BRANCH_FILE = os.path.join(
    PROJECT_DIR,
    "dataset",
    "processed",
    "branches.csv"
)

# OUTPUT DIRECTORY
OUTPUT_DIR = os.path.join(
    PROJECT_DIR,
    "reports",
    "figures",
    "branches"
)

# CREATE OUTPUT DIRECTORY
os.makedirs(OUTPUT_DIR, exist_ok=True)

# LOAD BRANCH DATASET
branches = pd.read_csv(BRANCH_FILE)

# VISUALIZATION THEME
sns.set_theme(style="whitegrid", palette="deep")

# REGION-WISE BRANCH COUNT
region_counts = branches["Region"].value_counts()

# DISPLAY RESULTS
print("\n========== REGION-WISE BRANCH DISTRIBUTION ==========")
print(region_counts)

# CREATE FIGURE
plt.figure(figsize=(10, 6))

# CREATE COUNT PLOT
ax = sns.countplot(
    data=branches,
    x="Region",
    order=region_counts.index
)

# ADD COUNT LABELS
for container in ax.containers:
    ax.bar_label(container)

# ADD TITLE AND LABELS
plt.title("Region-wise Branch Distribution", fontsize=15)
plt.xlabel("Region", fontsize=12)
plt.ylabel("Number of Branches", fontsize=12)

# ADJUST LAYOUT
plt.tight_layout()

# SAVE CHART
chart_path = os.path.join(
    OUTPUT_DIR,
    "01_region_wise_branch_distribution.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# DISPLAY CHART
plt.show()

print("\nChart saved successfully:", chart_path)






# STEP 4.4.2: STATE-WISE BRANCH DISTRIBUTION

# Count branches in each state
state_branch_counts = (
    branches["State"]
    .value_counts()
    .head(15)
    .sort_values(ascending=True)
)

# Display results
print("\n========== TOP 15 STATES BY BRANCH COUNT ==========")
print(state_branch_counts.sort_values(ascending=False))

# Create figure
plt.figure(figsize=(12, 7))

# Create horizontal bar chart
ax = sns.barplot(
    x=state_branch_counts.values,
    y=state_branch_counts.index,
    hue=state_branch_counts.index,
    palette="viridis",
    legend=False
)

# Add count labels
for container in ax.containers:
    ax.bar_label(container, padding=3)

# Add title and labels
plt.title("Top 15 States by Branch Count", fontsize=15)
plt.xlabel("Number of Branches", fontsize=12)
plt.ylabel("State", fontsize=12)

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "02_state_wise_branch_distribution.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)








# STEP 4.4.3: TOP CITIES BY BRANCH COUNT

# Count branches in each city
city_branch_counts = (
    branches["City"]
    .value_counts()
    .head(10)
    .sort_values(ascending=True)
)

# Display results
print("\n========== TOP 10 CITIES BY BRANCH COUNT ==========")
print(city_branch_counts.sort_values(ascending=False))

# Create figure
plt.figure(figsize=(12, 6))

# Create horizontal bar chart
ax = sns.barplot(
    x=city_branch_counts.values,
    y=city_branch_counts.index,
    hue=city_branch_counts.index,
    palette="mako",
    legend=False
)

# Add count labels
for container in ax.containers:
    ax.bar_label(container, padding=3)

# Add title and labels
plt.title("Top 10 Cities by Branch Count", fontsize=15)
plt.xlabel("Number of Branches", fontsize=12)
plt.ylabel("City", fontsize=12)

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "03_top_cities_by_branch_count.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)







# STEP 4.4.4: BRANCH TYPE DISTRIBUTION

# Count branches by type
branch_type_counts = branches["BranchType"].value_counts()

# Display results
print("\n========== BRANCH TYPE DISTRIBUTION ==========")
print(branch_type_counts)

# Create figure
plt.figure(figsize=(10, 6))

# Create count plot
ax = sns.countplot(
    data=branches,
    x="BranchType",
    order=branch_type_counts.index
)

# Add count labels
for container in ax.containers:
    ax.bar_label(container)

# Add title and labels
plt.title("Branch Type Distribution", fontsize=15)
plt.xlabel("Branch Type", fontsize=12)
plt.ylabel("Number of Branches", fontsize=12)

# Rotate labels if needed
plt.xticks(rotation=15)

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "04_branch_type_distribution.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)






# STEP 4.4.5: BRANCH TYPE PERCENTAGE

# Calculate branch type percentages
branch_type_percentage = (
    branches["BranchType"]
    .value_counts(normalize=True) * 100
)

# Display results
print("\n========== BRANCH TYPE PERCENTAGE ==========")
print(branch_type_percentage.round(2))

# Create figure
plt.figure(figsize=(9, 7))

# Create donut chart
plt.pie(
    branch_type_percentage.values,
    labels=branch_type_percentage.index,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4, "edgecolor": "white"},
    pctdistance=0.75
)

# Add center circle text
plt.text(
    0,
    0,
    f"Total\n{len(branches)}",
    ha="center",
    va="center",
    fontsize=14,
    fontweight="bold"
)

# Add title
plt.title("Branch Type Percentage Distribution", fontsize=15)

# Keep chart circular
plt.axis("equal")

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "05_branch_type_percentage.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)







# STEP 4.4.6: REGION VS BRANCH TYPE

# Create cross-tabulation
region_branch_type = pd.crosstab(
    branches["Region"],
    branches["BranchType"]
)

# Display results
print("\n========== REGION VS BRANCH TYPE ==========")
print(region_branch_type)

# Create figure
plt.figure(figsize=(12, 7))

# Create stacked bar chart
region_branch_type.plot(
    kind="bar",
    stacked=True,
    figsize=(12, 7),
    colormap="viridis"
)

# Add title and labels
plt.title("Region vs Branch Type Distribution", fontsize=15)
plt.xlabel("Region", fontsize=12)
plt.ylabel("Number of Branches", fontsize=12)

# Rotate X-axis labels
plt.xticks(rotation=0)

# Add legend
plt.legend(
    title="Branch Type",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "06_region_vs_branch_type.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)







# STEP 4.4.7: STATE-WISE BRANCH DISTRIBUTION BY REGION

# Create cross-tabulation between State and Region
state_region_counts = pd.crosstab(
    branches["State"],
    branches["Region"]
)

# Display results
print("\n========== STATE-WISE BRANCH DISTRIBUTION BY REGION ==========")
print(state_region_counts)

# Create figure
ax = state_region_counts.plot(
    kind="bar",
    figsize=(15, 7),
    width=0.8
)

# Add title and labels
plt.title(
    "State-wise Branch Distribution by Region",
    fontsize=15
)

plt.xlabel("State", fontsize=12)
plt.ylabel("Number of Branches", fontsize=12)

# Rotate state labels
plt.xticks(rotation=45, ha="right")

# Add legend
plt.legend(
    title="Region",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

# Add grid
plt.grid(axis="y", linestyle="--", alpha=0.4)

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "07_state_wise_branch_distribution_by_region.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)






# STEP 4.4.8: BRANCH DISTRIBUTION BY CITY AND REGION

# Create cross-tabulation
city_region_counts = pd.crosstab(
    branches["City"],
    branches["Region"]
)

# Display results
print("\n========== BRANCH DISTRIBUTION BY CITY AND REGION ==========")
print(city_region_counts)

# Create figure
plt.figure(figsize=(12, 10))

# Create heatmap
sns.heatmap(
    city_region_counts,
    annot=True,
    fmt="d",
    cmap="YlGnBu",
    linewidths=0.5
)

# Add title and labels
plt.title(
    "Branch Distribution by City and Region",
    fontsize=15
)

plt.xlabel("Region", fontsize=12)
plt.ylabel("City", fontsize=12)

# Adjust layout
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    OUTPUT_DIR,
    "08_branch_distribution_city_region_heatmap.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

print("\nChart saved successfully:", chart_path)







# STEP 4.4.9: BRANCH ANALYSIS DASHBOARD

# Create 2x2 dashboard
fig, axes = plt.subplots(2, 2, figsize=(16, 11))

# ----------------------------------
# CHART 1: REGION-WISE DISTRIBUTION
# ----------------------------------

region_counts = branches["Region"].value_counts()

sns.barplot(
    x=region_counts.index,
    y=region_counts.values,
    ax=axes[0, 0]
)

axes[0, 0].set_title("Region-wise Branch Distribution")
axes[0, 0].set_xlabel("Region")
axes[0, 0].set_ylabel("Number of Branches")

# ----------------------------------
# CHART 2: STATE-WISE DISTRIBUTION
# ----------------------------------

state_counts = (
    branches["State"]
    .value_counts()
    .head(10)
)

sns.barplot(
    x=state_counts.values,
    y=state_counts.index,
    ax=axes[0, 1]
)

axes[0, 1].set_title("Top 10 States by Branch Count")
axes[0, 1].set_xlabel("Number of Branches")
axes[0, 1].set_ylabel("State")

# ----------------------------------
# CHART 3: BRANCH TYPE DISTRIBUTION
# ----------------------------------

branch_type_counts = branches["BranchType"].value_counts()

sns.barplot(
    x=branch_type_counts.index,
    y=branch_type_counts.values,
    ax=axes[1, 0]
)

axes[1, 0].set_title("Branch Type Distribution")
axes[1, 0].set_xlabel("Branch Type")
axes[1, 0].set_ylabel("Number of Branches")

# ----------------------------------
# CHART 4: CITY-WISE DISTRIBUTION
# ----------------------------------

city_counts = (
    branches["City"]
    .value_counts()
    .head(10)
)

sns.barplot(
    x=city_counts.values,
    y=city_counts.index,
    ax=axes[1, 1]
)

axes[1, 1].set_title("Top 10 Cities by Branch Count")
axes[1, 1].set_xlabel("Number of Branches")
axes[1, 1].set_ylabel("City")

# ----------------------------------
# MAIN DASHBOARD TITLE
# ----------------------------------

fig.suptitle(
    "Banking Branch Analysis Dashboard",
    fontsize=18,
    fontweight="bold"
)

# Adjust layout
plt.tight_layout(rect=[0, 0, 1, 0.96])

# Save dashboard
chart_path = os.path.join(
    OUTPUT_DIR,
    "09_branch_analysis_dashboard.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Display dashboard
plt.show()

print("\nBranch Analysis Dashboard saved successfully:", chart_path)
