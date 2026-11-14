
from pathlib import Path
import pandas as pd


# Project Directory
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Customer Dataset Path
DATASET_PATH = PROJECT_DIR / "dataset" / "processed" / "customers.csv"

# Load Customer Dataset
customers = pd.read_csv(DATASET_PATH)


print("\n========== CUSTOMER DATASET OVERVIEW ==========")

print("\nDataset Shape:")
print(customers.shape)

print("\nFirst 5 Records:")
print(customers.head())

print("\nDataset Information:")
customers.info()

print("\nStatistical Summary:")
print(customers.describe(include="all"))






# Total Customer Analysis

total_customers = customers["CustomerID"].nunique()

print("\n========== TOTAL CUSTOMER ANALYSIS ==========")
print(f"Total Unique Customers: {total_customers}")





# Gender Distribution Analysis

gender_counts = customers["Gender"].value_counts()

gender_percentage = customers["Gender"].value_counts(normalize=True) * 100

print("\n========== GENDER DISTRIBUTION ANALYSIS ==========")

print("\nGender-wise Customer Count:")
print(gender_counts)

print("\nGender-wise Percentage:")
print(gender_percentage.round(2))






# Age Distribution Analysis

average_age = customers["Age"].mean()
minimum_age = customers["Age"].min()
maximum_age = customers["Age"].max()
median_age = customers["Age"].median()

print("\n========== AGE DISTRIBUTION ANALYSIS ==========")

print(f"Average Customer Age: {average_age:.2f}")
print(f"Minimum Customer Age: {minimum_age}")
print(f"Maximum Customer Age: {maximum_age}")
print(f"Median Customer Age: {median_age}")






# Age Group-wise Customer Analysis

bins = [17, 25, 35, 45, 60, 75]

labels = [
    "Young Adults",
    "Adults",
    "Middle Aged",
    "Mature Adults",
    "Senior Customers"
]

customers["AgeGroup"] = pd.cut(
    customers["Age"],
    bins=bins,
    labels=labels
)

age_group_counts = customers["AgeGroup"].value_counts().sort_index()

print("\n========== AGE GROUP-WISE CUSTOMER ANALYSIS ==========")

print("\nAge Group-wise Customer Count:")
print(age_group_counts)





# Age Group-wise Percentage Analysis

age_group_percentage = (
    customers["AgeGroup"].value_counts(normalize=True).sort_index() * 100
)

print("\n========== AGE GROUP-WISE PERCENTAGE ANALYSIS ==========")

print("\nAge Group-wise Customer Percentage:")
print(age_group_percentage.round(2))







# Customer Segment Distribution Analysis

segment_counts = customers["CustomerSegment"].value_counts()

segment_percentage = (
    customers["CustomerSegment"].value_counts(normalize=True) * 100
)

print("\n========== CUSTOMER SEGMENT DISTRIBUTION ANALYSIS ==========")

print("\nSegment-wise Customer Count:")
print(segment_counts)

print("\nSegment-wise Customer Percentage:")
print(segment_percentage.round(2))






# State-wise Customer Analysis

state_counts = customers["State"].value_counts()

print("\n========== STATE-WISE CUSTOMER ANALYSIS ==========")

print("\nTop 10 States by Customer Count:")
print(state_counts.head(10))




# City-wise Customer Analysis

city_counts = customers["City"].value_counts()

print("\n========== CITY-WISE CUSTOMER ANALYSIS ==========")

print("\nTop 10 Cities by Customer Count:")
print(city_counts.head(10))







# Final Customer Business Insights

print("\n========== FINAL CUSTOMER BUSINESS INSIGHTS ==========")

print(f"Total Customers: {customers['CustomerID'].nunique()}")

print(f"Average Customer Age: {customers['Age'].mean():.2f}")

print(f"Most Common Gender: {customers['Gender'].mode()[0]}")

print(f"Most Common Customer Segment: {customers['CustomerSegment'].mode()[0]}")

print(f"Top State: {customers['State'].value_counts().idxmax()}")

print(f"Top City: {customers['City'].value_counts().idxmax()}")

print(f"Largest Age Group: {customers['AgeGroup'].value_counts().idxmax()}")
