
from pathlib import Path
import pandas as pd

# PROJECT DIRECTORY
PROJECT_DIR = Path(__file__).resolve().parents[2]

# DATASET PATH
DATASET_PATH = PROJECT_DIR / "dataset" / "processed" / "branches.csv"

# LOAD DATASET
branches = pd.read_csv(DATASET_PATH)

# DATASET OVERVIEW
print("\n========== BRANCH DATASET OVERVIEW ==========")

print("\nDataset Shape:")
print(branches.shape)

print("\nFirst 5 Records:")
print(branches.head())

print("\nDataset Information:")
print(branches.info())

print("\nStatistical Summary:")
print(branches.describe(include="all"))





# STEP 2: TOTAL BRANCHES ANALYSIS

total_branches = branches["BranchID"].nunique()

print("\n========== TOTAL BRANCHES ANALYSIS ==========")

print(f"\nTotal Branches: {total_branches}")

print("\nUnique Branch IDs:")
print(branches["BranchID"].nunique())






# STEP 3: REGION-WISE BRANCH DISTRIBUTION

region_counts = branches["Region"].value_counts()

print("\n========== REGION-WISE BRANCH DISTRIBUTION ==========")

print("\nRegion-wise Branch Count:")
print(region_counts)

print("\nRegion with Highest Branches:")
print(region_counts.idxmax())

print("\nHighest Branch Count:")
print(region_counts.max())

print("\nTotal Regions:")
print(branches["Region"].nunique())





# STEP 4: STATE-WISE BRANCH DISTRIBUTION

state_counts = branches["State"].value_counts()

print("\n========== STATE-WISE BRANCH DISTRIBUTION ==========")

print("\nState-wise Branch Count:")
print(state_counts)

print("\nTop 5 States by Branch Count:")
print(state_counts.head(5))

print("\nState with Highest Branches:")
print(state_counts.idxmax())

print("\nHighest Branch Count:")
print(state_counts.max())

print("\nTotal States:")
print(branches["State"].nunique())








# STEP 5: CITY-WISE BRANCH DISTRIBUTION

city_counts = branches["City"].value_counts()

print("\n========== CITY-WISE BRANCH DISTRIBUTION ==========")

print("\nCity-wise Branch Count:")
print(city_counts)

print("\nTop 5 Cities by Branch Count:")
print(city_counts.head(5))

print("\nCity with Highest Branches:")
print(city_counts.idxmax())

print("\nHighest Branch Count:")
print(city_counts.max())

print("\nTotal Cities:")
print(branches["City"].nunique())








# STEP 6: BRANCH TYPE DISTRIBUTION

branch_type_counts = branches["BranchType"].value_counts()

print("\n========== BRANCH TYPE DISTRIBUTION ==========")

print("\nBranch Type-wise Count:")
print(branch_type_counts)

print("\nMost Common Branch Type:")
print(branch_type_counts.idxmax())

print("\nHighest Branch Type Count:")
print(branch_type_counts.max())

print("\nTotal Branch Types:")
print(branches["BranchType"].nunique())






# STEP 7: BRANCH TYPE PERCENTAGE ANALYSIS

branch_type_percentage = (
    branches["BranchType"].value_counts(normalize=True) * 100
)

print("\n========== BRANCH TYPE PERCENTAGE ANALYSIS ==========")

print("\nBranch Type-wise Percentage:")
print(branch_type_percentage.round(2))

print("\nTotal Percentage:")
print(branch_type_percentage.sum().round(2))



# STEP 8: BRANCH OPENING YEAR ANALYSIS

branches["OpenedDate"] = pd.to_datetime(branches["OpenedDate"])

branches["OpeningYear"] = branches["OpenedDate"].dt.year

yearly_branch_counts = (
    branches["OpeningYear"].value_counts().sort_index()
)

print("\n========== BRANCH OPENING YEAR ANALYSIS ==========")

print("\nYear-wise New Branches:")
print(yearly_branch_counts)

print("\nYear with Highest Branch Openings:")
print(yearly_branch_counts.idxmax())

print("\nHighest Number of Branch Openings:")
print(yearly_branch_counts.max())

print("\nEarliest Opening Year:")
print(branches["OpeningYear"].min())

print("\nLatest Opening Year:")
print(branches["OpeningYear"].max())






# STEP 9: REGION VS BRANCH TYPE ANALYSIS

region_branch_type = pd.crosstab(
    branches["Region"],
    branches["BranchType"]
)

print("\n========== REGION VS BRANCH TYPE ANALYSIS ==========")

print("\nRegion vs Branch Type:")
print(region_branch_type)

print("\nRegion-wise Total Branches:")
print(region_branch_type.sum(axis=1))

print("\nBranch Type-wise Total Branches:")
print(region_branch_type.sum(axis=0))






# STEP 10: FINAL BRANCH BUSINESS INSIGHTS

print("\n========== FINAL BRANCH BUSINESS INSIGHTS ==========")

print(f"Total Branches: {branches['BranchID'].nunique()}")

print(f"Total States: {branches['State'].nunique()}")

print(f"Total Cities: {branches['City'].nunique()}")

print(f"Total Regions: {branches['Region'].nunique()}")

print(f"Most Common Region: {branches['Region'].mode()[0]}")

print(f"State with Highest Branches: {branches['State'].value_counts().idxmax()}")

print(f"City with Highest Branches: {branches['City'].value_counts().idxmax()}")

print(f"Most Common Branch Type: {branches['BranchType'].mode()[0]}")

print(f"Year with Highest Branch Openings: {branches['OpeningYear'].value_counts().idxmax()}")

print(f"Highest Branch Opening Count: {branches['OpeningYear'].value_counts().max()}")
