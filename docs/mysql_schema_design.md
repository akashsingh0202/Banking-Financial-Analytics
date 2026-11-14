
# Banking Financial Analytics - MySQL Schema Design

## 1. branches
- BranchID: VARCHAR(10)
- BranchName: VARCHAR(100)
- City: VARCHAR(100)
- State: VARCHAR(100)
- Region: VARCHAR(50)
- BranchType: VARCHAR(50)
- OpenedDate: DATE

## 2. customers
- CustomerID: VARCHAR(15)
- CustomerName: VARCHAR(100)
- Age: INT
- Gender: VARCHAR(20)
- City: VARCHAR(100)
- State: VARCHAR(100)
- CustomerSegment: VARCHAR(50)
- JoinDate: DATE

## 3. accounts
- AccountID: VARCHAR(15)
- CustomerID: VARCHAR(15)
- BranchID: VARCHAR(10)
- AccountType: VARCHAR(50)
- OpeningDate: DATE
- AccountStatus: VARCHAR(30)
- CurrentBalance: DECIMAL(15,2)
- Currency: VARCHAR(10)

## 4. transactions
- TransactionID: VARCHAR(20)
- AccountID: VARCHAR(15)
- TransactionDate: DATE
- TransactionType: VARCHAR(50)
- Amount: DECIMAL(15,2)
- TransactionStatus: VARCHAR(30)
- Channel: VARCHAR(50)
- ReferenceNumber: VARCHAR(50)
- Description: VARCHAR(255)

## 5. loans
- LoanID: VARCHAR(15)
- CustomerID: VARCHAR(15)
- AccountID: VARCHAR(15)
- BranchID: VARCHAR(10)
- LoanType: VARCHAR(50)
- LoanAmount: DECIMAL(15,2)
- InterestRate: DECIMAL(5,2)
- TenureMonths: INT
- ApplicationDate: DATE
- LoanStatus: VARCHAR(30)
- EMIAmount: DECIMAL(15,2)

## 6. cards
- CardID: VARCHAR(20)
- CustomerID: VARCHAR(15)
- AccountID: VARCHAR(15)
- CardType: VARCHAR(30)
- IssueDate: DATE
- ExpiryYear: SMALLINT
- CardStatus: VARCHAR(30)
- CreditLimit: DECIMAL(15,2)
