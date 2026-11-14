# Banking & Financial Analytics Dataset

## Important note
This is a **synthetic, fictional dataset** created for portfolio learning and analysis. It does not contain real customer, bank, or account information. Amounts are in INR unless stated otherwise.

## Files and row counts
| File | Approx. rows | Purpose |
|---|---:|---|
| branches.csv | 35 | Bank branch reference |
| customers.csv | 12,000 | Customer profile and segment |
| accounts.csv | ~15,800 | Customer bank accounts and current balance |
| transactions.csv | 100,000 | Deposits, withdrawals, transfers, EMI and card-payment activity |
| loans.csv | 4,500 | Loan applications and loan portfolio |
| cards.csv | 8,000 | Debit and credit card records |

## Key columns
- `branches.csv`: BranchID (primary key), BranchName, City, State, Region, BranchType, OpenedDate
- `customers.csv`: CustomerID (primary key), CustomerName, Age, Gender, City, State, CustomerSegment, JoinDate
- `accounts.csv`: AccountID (primary key), CustomerID (foreign key), BranchID (foreign key), AccountType, OpeningDate, AccountStatus, CurrentBalance, Currency
- `transactions.csv`: TransactionID (primary key), AccountID (foreign key), TransactionDate, TransactionType, Amount, TransactionStatus, Channel, ReferenceNumber, Description
- `loans.csv`: LoanID (primary key), CustomerID, AccountID, BranchID, LoanType, LoanAmount, InterestRate, TenureMonths, ApplicationDate, LoanStatus, EMIAmount
- `cards.csv`: CardID (primary key), CustomerID, AccountID, CardType, IssueDate, ExpiryYear, CardStatus, CreditLimit

## Suggested relationships
- customers.CustomerID 1-to-many accounts.CustomerID
- branches.BranchID 1-to-many accounts.BranchID
- accounts.AccountID 1-to-many transactions.AccountID
- customers.CustomerID 1-to-many loans.CustomerID
- accounts.AccountID 1-to-many loans.AccountID
- customers.CustomerID 1-to-many cards.CustomerID
- accounts.AccountID 1-to-many cards.AccountID

## Data notes
- Dates cover a mix of historical account/loan/card dates and transaction activity from 2023-01-01 to 2025-12-31.
- Transactions include successful, failed, and reversed records. Filter transaction status appropriately before calculating completed transaction totals.
- `CurrentBalance` is an account-level snapshot field, not a historical daily balance.
- `EMIAmount` is a synthetic indicative value, not a calculated amortization schedule.
- Data is intentionally suitable for Python, SQL, Excel, and Power BI practice. Validate relationships and data types before analysis.
