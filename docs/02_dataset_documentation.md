# Dataset Documentation

## 1. Dataset Overview

The Banking & Financial Analytics project contains six datasets representing different banking operations.

| Dataset | Records |
|---|---:|
| Customers | 12,000 |
| Accounts | 15,781 |
| Branches | 35 |
| Transactions | 100,000 |
| Loans | 4,500 |
| Cards | 8,000 |
| **Total** | **140,316** |

## 2. Dataset Details

### 2.1 Branches

**Purpose:** Analyze bank branch distribution and geographical performance.

| Column | Data Type |
|---|---|
| BranchID | VARCHAR(10) |
| BranchName | VARCHAR(100) |
| City | VARCHAR(100) |
| State | VARCHAR(100) |
| Region | VARCHAR(50) |
| BranchType | VARCHAR(50) |
| OpenedDate | DATE |

### 2.2 Customers

**Purpose:** Analyze customer demographics, segments, and geographical distribution.

| Column | Data Type |
|---|---|
| CustomerID | VARCHAR(15) |
| CustomerName | VARCHAR(100) |
| Age | INT |
| Gender | VARCHAR(20) |
| City | VARCHAR(100) |
| State | VARCHAR(100) |
| CustomerSegment | VARCHAR(50) |
| JoinDate | DATE |

### 2.3 Accounts

**Purpose:** Analyze account types, account status, balances, and branch relationships.

| Column | Data Type |
|---|---|
| AccountID | VARCHAR(15) |
| CustomerID | VARCHAR(15) |
| BranchID | VARCHAR(10) |
| AccountType | VARCHAR(50) |
| OpeningDate | DATE |
| AccountStatus | VARCHAR(30) |
| CurrentBalance | DECIMAL(15,2) |
| Currency | VARCHAR(10) |

### 2.4 Transactions

**Purpose:** Analyze transaction volume, transaction amounts, statuses, and channels.

| Column | Data Type |
|---|---|
| TransactionID | VARCHAR(20) |
| AccountID | VARCHAR(15) |
| TransactionDate | DATE |
| TransactionType | VARCHAR(50) |
| Amount | DECIMAL(15,2) |
| TransactionStatus | VARCHAR(30) |
| Channel | VARCHAR(50) |
| ReferenceNumber | VARCHAR(50) |
| Description | VARCHAR(255) |

### 2.5 Loans

**Purpose:** Analyze loan portfolios, loan amounts, interest rates, tenure, and loan status.

| Column | Data Type |
|---|---|
| LoanID | VARCHAR(15) |
| CustomerID | VARCHAR(15) |
| AccountID | VARCHAR(15) |
| BranchID | VARCHAR(10) |
| LoanType | VARCHAR(50) |
| LoanAmount | DECIMAL(15,2) |
| InterestRate | DECIMAL(5,2) |
| TenureMonths | INT |
| ApplicationDate | DATE |
| LoanStatus | VARCHAR(30) |
| EMIAmount | DECIMAL(15,2) |

### 2.6 Cards

**Purpose:** Analyze card types, card status, credit limits, issuance, and expiry information.

| Column | Data Type |
|---|---|
| CardID | VARCHAR(20) |
| CustomerID | VARCHAR(15) |
| AccountID | VARCHAR(15) |
| CardType | VARCHAR(30) |
| IssueDate | DATE |
| ExpiryYear | SMALLINT |
| CardStatus | VARCHAR(30) |
| CreditLimit | DECIMAL(15,2) |

## 3. Dataset Storage

- `dataset/raw/` – Original datasets.
- `dataset/processed/` – Cleaned and validated datasets.

## 4. Data Quality and Validation

Python validation covered:

- Missing values.
- Duplicate records.
- Data types.
- Primary key uniqueness.
- Foreign key integrity.
- Date validation.
- Data consistency.

## 5. Database Structure

The six datasets are represented by six MySQL tables:

1. branches
2. customers
3. accounts
4. transactions
5. loans
6. cards

The database schema uses customer, account, and branch identifiers to represent relationships between banking entities.