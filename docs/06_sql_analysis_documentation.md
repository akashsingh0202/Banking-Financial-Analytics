# Banking & Financial Analytics – SQL Analysis Documentation

## 1. Introduction

SQL was used in the Banking & Financial Analytics project to store, manage, validate, and analyze structured banking data.

MySQL served as the relational database for the six banking datasets.

## 2. Database Overview

The project uses the following six tables:

| Table Name | Records |
|---|---:|
| customers | 12,000 |
| accounts | 15,781 |
| branches | 35 |
| transactions | 100,000 |
| loans | 4,500 |
| cards | 8,000 |

**Total Records:** 140,316

## 3. Database Design

The database contains six tables representing major banking entities.

The tables are connected through their corresponding identifier columns, such as CustomerID, AccountID, and BranchID, to support relational analysis.

The detailed column definitions and data types are documented in `mysql_schema_design.md`.

## 4. SQL Analysis Topics

The following SQL concepts and analysis areas were covered:

1. Database Exploration
2. Banking KPI Analysis
3. GROUP BY and HAVING
4. JOIN Analysis
5. Subqueries
6. CASE Statements
7. Common Table Expressions (CTEs)
8. Window Functions
9. LAG and LEAD Functions
10. Running Totals
11. Final Business Analysis

## 5. SQL Script Organization

SQL scripts are maintained in the following project directories:

### Database Scripts
- `sql/database/01_create_database.sql`
- `sql/database/02_create_tables.sql`

### Analysis Scripts
- `sql/analysis/01_database_exploration.sql`
- `sql/analysis/02_banking_kpi_analysis.sql`
- `sql/analysis/03_group_by_having_analysis.sql`
- `sql/analysis/04_join_analysis.sql`
- `sql/analysis/05_subquery_analysis.sql`
- `sql/analysis/06_case_statement_analysis.sql`
- `sql/analysis/07_cte_analysis.sql`
- `sql/analysis/08_window_functions_analysis.sql`
- `sql/analysis/09_lag_lead_running_totals.sql`
- `sql/analysis/10_final_business_analysis.sql`

## 6. Business Applications

SQL analysis supports banking-related questions such as:

- How are customers distributed across different segments?
- What is the distribution of account types and statuses?
- How does transaction activity change over time?
- Which branches have higher operational activity?
- How are loans distributed across loan types and statuses?
- How are cards distributed across card types and statuses?

## 7. Conclusion

SQL played an important role in transforming structured banking datasets into meaningful analytical results. The project demonstrates the use of relational database concepts and advanced SQL techniques for banking analytics.