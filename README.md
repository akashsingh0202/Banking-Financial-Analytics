# Banking & Financial Analytics

An end-to-end data analytics project focused on analyzing banking operations, customer behavior, account activity, transactions, loans, credit cards, and branch performance using Python, MySQL, SQL, and Power BI.

## Project Overview

The **Banking & Financial Analytics** project demonstrates an end-to-end analytics workflow, starting from data understanding and cleaning to exploratory data analysis, database integration, SQL analysis, visualization, and dashboard development.

The project uses six banking datasets containing approximately **140,316 records** across customers, accounts, branches, transactions, loans, and credit cards.

## Project Scope

| Dataset | Records |
|---|---:|
| Customers | 12,000 |
| Accounts | 15,781 |
| Branches | 35 |
| Transactions | 100,000 |
| Loans | 4,500 |
| Cards | 8,000 |
| **Total** | **140,316** |

## Tools & Technologies

- **Programming:** Python
- **Libraries:** Pandas, NumPy, Matplotlib, Seaborn
- **Database:** MySQL
- **Query Language:** SQL
- **Visualization:** Power BI
- **Development Environment:** VS Code
- **Version Control:** Git & GitHub

## Project Workflow

1. Data Understanding
2. Data Cleaning and Validation
3. Exploratory Data Analysis (EDA)
4. Python-Based Business Analysis
5. Data Visualization
6. Python–MySQL Integration
7. SQL-Based Business Analysis
8. Power BI Data Integration and Dashboard Development
9. Project Documentation and Final Report

## Repository Structure

```text
Banking-Financial-Analytics/
│
├── dataset/
│   ├── raw/
│   ├── processed/
│   └── reference/
│
├── docs/
│   ├── 01_project_overview.md
│   ├── 02_dataset_documentation.md
│   ├── 03_project_methodology.md
│   ├── 04_business_insights.md
│   ├── 05_business_recommendations.md
│   ├── 06_sql_analysis_documentation.md
│   ├── 07_python_analysis_documentation.md
│   ├── 08_project_conclusion.md
│   └── mysql_schema_design.md
│
├── excel/
│
├── power-bi/
│   ├── Banking_Financial_Dashboard.pbix
│   └── screenshots/
│
├── reports/
│   └── figures/
│       └── Banking_Financial_Analytics_Report.pdf
│
├── sql/
│   ├── analysis/
│   ├── database/
│   └── validation/
│
├── src/
│   ├── analysis/
│   ├── data/
│   ├── database/
│   └── visualization/
│
├── .gitignore
└── README.md
```

## Python Analysis

Python was used for data understanding, cleaning, validation, exploratory analysis, business analysis, and visualization.

Analysis was performed separately for:

- Customer Analysis
- Account Analysis
- Branch Analysis
- Transaction Analysis
- Loan Analysis
- Credit Card Analysis

## SQL Analysis

SQL analysis was performed using MySQL to explore banking data and answer business questions.

Topics covered:

- Database Exploration
- Banking KPI Analysis
- GROUP BY and HAVING
- JOIN Operations
- Subqueries
- CASE Statements
- Common Table Expressions (CTEs)
- Window Functions
- LAG and LEAD
- Running Totals
- Final Business Analysis

## Power BI Dashboard

An interactive Power BI dashboard was developed with the following pages:

1. Cover Page
2. Executive Overview
3. Customer & Account Analytics
4. Transaction Analytics
5. Branch Performance
6. Loan Portfolio Analytics
7. Credit Card Analytics
8. Data Quality & Reconciliation

### Dashboard Screenshots

**Cover Page**

![Cover Page](power-bi/screenshots/01_cover_page.png.png)

**Executive Overview**

![Executive Overview](power-bi/screenshots/02_executive_overview.png.png)

**Customer & Account Analytics**

![Customer and Account Analytics](power-bi/screenshots/03_customer_account_analytics.png.png)

**Transaction Analytics**

![Transaction Analytics](power-bi/screenshots/04_transaction_analytics.png.png)

**Branch Performance