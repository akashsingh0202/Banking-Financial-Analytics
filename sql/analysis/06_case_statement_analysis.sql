
USE banking_financial_analytics;

-- 1. Customer Age Group Classification
SELECT
    CustomerID,
    CustomerName,
    Age,
    CASE
        WHEN Age < 30 THEN 'Young'
        WHEN Age < 50 THEN 'Middle Aged'
        ELSE 'Senior'
    END AS AgeGroup
FROM customers
ORDER BY Age;

-- 2. Account Balance Classification
SELECT
    AccountID,
    CustomerID,
    AccountType,
    CurrentBalance,
    CASE
        WHEN CurrentBalance < 10000 THEN 'Low Balance'
        WHEN CurrentBalance < 100000 THEN 'Medium Balance'
        ELSE 'High Balance'
    END AS BalanceCategory
FROM accounts
ORDER BY CurrentBalance DESC;

-- 3. Transaction Amount Classification
SELECT
    TransactionID,
    TransactionType,
    Amount,
    CASE
        WHEN Amount < 1000 THEN 'Small Transaction'
        WHEN Amount < 10000 THEN 'Medium Transaction'
        ELSE 'Large Transaction'
    END AS TransactionCategory
FROM transactions
ORDER BY Amount DESC;

-- 4. Transaction Status Classification
SELECT
    TransactionID,
    Amount,
    TransactionStatus,
    CASE
        WHEN TransactionStatus = 'Successful' THEN 'Completed'
        WHEN TransactionStatus = 'Failed' THEN 'Unsuccessful'
        WHEN TransactionStatus = 'Reversed' THEN 'Refunded / Reversed'
        ELSE 'Other'
    END AS StatusCategory
FROM transactions;

-- 5. Loan Amount Classification
SELECT
    LoanID,
    CustomerID,
    LoanType,
    LoanAmount,
    CASE
        WHEN LoanAmount < 100000 THEN 'Small Loan'
        WHEN LoanAmount < 1000000 THEN 'Medium Loan'
        ELSE 'Large Loan'
    END AS LoanCategory
FROM loans
ORDER BY LoanAmount DESC;

-- 6. Loan Status Classification
SELECT
    LoanID,
    LoanType,
    LoanAmount,
    LoanStatus,
    CASE
        WHEN LoanStatus = 'Approved' THEN 'Accepted'
        WHEN LoanStatus = 'Active' THEN 'Ongoing'
        WHEN LoanStatus = 'Rejected' THEN 'Declined'
        WHEN LoanStatus = 'Closed' THEN 'Closed'
        ELSE 'Other'
    END AS LoanStatusCategory
FROM loans;
-- 7. Customer Age Group Summary
SELECT
    CASE
        WHEN Age < 30 THEN 'Young'
        WHEN Age < 50 THEN 'Middle Aged'
        ELSE 'Senior'
    END AS AgeGroup,
    COUNT(*) AS TotalCustomers,
    ROUND(AVG(Age), 2) AS AverageAge
FROM customers
GROUP BY AgeGroup
ORDER BY AverageAge;

-- 8. Transaction Status Summary
SELECT
    CASE
        WHEN TransactionStatus = 'Successful' THEN 'Completed'
        WHEN TransactionStatus = 'Failed' THEN 'Unsuccessful'
        WHEN TransactionStatus = 'Reversed' THEN 'Refunded / Reversed'
        ELSE 'Other'
    END AS StatusCategory,
    COUNT(*) AS TotalTransactions,
    ROUND(SUM(Amount), 2) AS TotalAmount
FROM transactions
GROUP BY StatusCategory;

-- 9. Account Balance Category Summary
SELECT
    CASE
        WHEN CurrentBalance < 10000 THEN 'Low Balance'
        WHEN CurrentBalance < 100000 THEN 'Medium Balance'
        ELSE 'High Balance'
    END AS BalanceCategory,
    COUNT(*) AS TotalAccounts,
    ROUND(AVG(CurrentBalance), 2) AS AverageBalance,
    ROUND(SUM(CurrentBalance), 2) AS TotalBalance
FROM accounts
GROUP BY BalanceCategory;

-- 10. Loan Type-wise Amount Classification
SELECT
    LoanType,
    CASE
        WHEN LoanAmount < 100000 THEN 'Small Loan'
        WHEN LoanAmount < 1000000 THEN 'Medium Loan'
        ELSE 'Large Loan'
    END AS LoanCategory,
    COUNT(*) AS TotalLoans,
    ROUND(AVG(LoanAmount), 2) AS AverageLoanAmount
FROM loans
GROUP BY LoanType, LoanCategory
ORDER BY LoanType, LoanCategory;

