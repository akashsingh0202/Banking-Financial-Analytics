# Project Methodology

## 1. Introduction

The Banking & Financial Analytics project follows an end-to-end data analytics workflow. It transforms raw banking datasets into structured, validated, and meaningful information using Python, MySQL, SQL, and Power BI.

## 2. Project Workflow

The project follows these stages:

1. Dataset understanding
2. Data cleaning and validation
3. Exploratory Data Analysis (EDA)
4. Business insights and visualization
5. MySQL database integration
6. SQL business analysis
7. Power BI data integration and modeling
8. Interactive dashboard development

## 3. Python Data Processing

Python was used for data understanding, cleaning, validation, analysis, and visualization.

### Libraries Used

| Library | Purpose |
|---|---|
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |

### Data Cleaning and Validation

The following activities were performed:

- Dataset structure and column inspection.
- Missing value identification.
- Duplicate record validation.
- Data type verification and correction.
- Date validation.
- Primary key uniqueness checks.
- Foreign key integrity checks.
- Data consistency validation.

The cleaned datasets were stored in the `dataset/processed/` directory.

## 4. Exploratory Data Analysis

EDA was performed across all six banking datasets.

| Dataset | Analysis Focus |
|---|---|
| Customers | Demographics, age groups, segments, geographical distribution |
| Accounts | Account types, status, balances, opening trends |
| Branches | Region, state, city, and branch type distribution |
| Transactions | Transaction volume, amount, type, status, and channel |
| Loans | Loan types, status, amount, interest rate, and tenure |
| Cards | Card types, status, credit limits, networks, and expiry |

## 5. Data Visualization

Matplotlib and Seaborn were used to create visual representations of the analysis.

The project includes:
- Distribution charts.
- Percentage charts.
- Trend analysis.
- Comparative analysis.
- Heatmaps.
- Dataset-level analytical dashboards.

Visualizations are organized under `reports/figures/`.

## 6. MySQL Database Integration

MySQL was used to store and manage the processed banking datasets.

The database integration process included:

- Testing the Python–MySQL connection.
- Inspecting dataset schemas.
- Creating the database and tables.
- Loading processed datasets into MySQL.
- Validating primary and foreign key relationships.
- Verifying loaded records and table structures.

The database contains six tables:

1. branches
2. customers
3. accounts
4. transactions
5. loans
6. cards

## 7. SQL Business Analysis

SQL was used to perform banking-related business analysis.

The analysis covered:

- Database exploration.
- Banking KPI calculations.
- GROUP BY and HAVING.
- JOIN operations.
- Subqueries.
- CASE statements.
- Common Table Expressions (CTEs).
- Window functions.
- LAG and LEAD.
- Running totals.
- Final business analysis.

SQL scripts are organized in the `sql/analysis/` directory.

## 8. Power BI Data Integration and Modeling

Power BI was used to integrate the banking data, create a data model, and develop analytical measures.

The modeling workflow included:

- Importing banking datasets.
- Creating table relationships.
- Organizing fact and dimension tables.
- Creating DAX measures.
- Building KPI calculations.
- Configuring slicers and interactions.

## 9. Power BI Dashboard Development

An interactive report was developed with a cover page and seven analytical pages:

1. Executive Overview
2. Customer & Account Analytics
3. Transaction Analytics
4. Branch Performance
5. Loan Portfolio Analytics
6. Credit Card Analytics
7. Data Quality & Reconciliation

The dashboard includes KPI cards, charts, slicers, navigation, and consistent visual formatting.

## 10. Project Deliverables

The project deliverables include:

- Raw and processed banking datasets.
- Python data processing scripts.
- Exploratory data analysis scripts.
- Data visualizations.
- MySQL database scripts.
- SQL business analysis scripts.
- Power BI dashboard.
- Project documentation and final report.

## 11. Conclusion

The project demonstrates an end-to-end banking data analytics workflow by combining Python-based data processing, MySQL database integration, advanced SQL analysis, and interactive Power BI reporting.