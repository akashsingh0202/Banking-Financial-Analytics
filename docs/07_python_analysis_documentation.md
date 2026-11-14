# Banking & Financial Analytics – Python Analysis Documentation

## 1. Introduction

Python was used throughout the project for data understanding, data cleaning, data validation, exploratory data analysis (EDA), and data visualization.

The analysis was performed using Python scripts in Visual Studio Code.

## 2. Python Libraries

The project uses the following libraries:

| Library | Purpose |
|---|---|
| Pandas | Data loading, manipulation, and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical data visualization |

## 3. Data Processing

The Python workflow included:

- Loading raw CSV datasets.
- Understanding dataset dimensions and column structures.
- Checking data types.
- Identifying missing values.
- Checking duplicate records.
- Validating primary and foreign key relationships.
- Converting date columns into appropriate date formats.
- Saving cleaned datasets in the processed data directory.

## 4. Exploratory Data Analysis

EDA was performed on all six datasets:

1. Customers – 12,000 records
2. Accounts – 15,781 records
3. Branches – 35 records
4. Transactions – 100,000 records
5. Loans – 4,500 records
6. Cards – 8,000 records

The analysis examined distributions, trends, comparisons, and relationships relevant to banking operations.

## 5. Data Visualization

Matplotlib and Seaborn were used to create visual representations of the analytical findings.

Visualizations included:

- Distribution charts
- Percentage charts
- Trend charts
- Comparative charts
- Relationship analysis
- Dataset-level analytical dashboards

The generated figures are organized under `reports/figures/` by dataset.

## 6. Python Script Organization

### Data Processing
- `src/data/01_data_understanding.py`
- `src/data/02_data_cleaning.py`

### Dataset Analysis
- `src/analysis/01_customer_analysis.py`
- `src/analysis/02_account_analysis.py`
- `src/analysis/03_branch_analysis.py`
- `src/analysis/04_transaction_analysis.py`
- `src/analysis/05_loan_analysis.py`
- `src/analysis/06_card_analysis.py`

### Visualization
- `src/visualization/00_visualization_setup.py`
- `src/visualization/01_customer_visualization.py`
- `src/visualization/02_account_visualization.py`
- `src/visualization/03_branch_visualization.py`
- `src/visualization/04_transaction_visualization.py`
- `src/visualization/05_loan_visualization.py`
- `src/visualization/06_card_visualization.py`
- `src/visualization/07_visualization_review.py`

## 7. Conclusion

Python provided the foundation for data preparation and exploratory analysis in this project. Its libraries helped transform raw banking datasets into structured, validated, and visual analytical outputs.