
-- =====================================================
-- BANKING & FINANCIAL ANALYTICS
-- STEP 6.4: JOIN ANALYSIS
-- =====================================================

USE banking_financial_analytics;


-- QUERY 1: Customers With Their Accounts

SELECT
    c.CustomerID,
    c.CustomerName,
    a.AccountID,
    a.AccountType,
    a.CurrentBalance
FROM customers c
INNER JOIN accounts a
    ON c.CustomerID = a.CustomerID
ORDER BY c.CustomerID;


-- QUERY 2: All Customers Including Those Without Accounts

SELECT
    c.CustomerID,
    c.CustomerName,
    a.AccountID,
    a.AccountType
FROM customers c
LEFT JOIN accounts a
    ON c.CustomerID = a.CustomerID
ORDER BY c.CustomerID;


-- QUERY 3: Customers With Their Branch Details

SELECT
    c.CustomerName,
    c.City AS CustomerCity,
    a.AccountID,
    b.BranchName,
    b.City AS BranchCity,
    b.Region
FROM customers c
INNER JOIN accounts a
    ON c.CustomerID = a.CustomerID
INNER JOIN branches b
    ON a.BranchID = b.BranchID;


-- QUERY 4: Transaction Details With Customer Names

SELECT
    t.TransactionID,
    c.CustomerName,
    t.TransactionType,
    t.Amount,
    t.TransactionStatus,
    t.TransactionDate
FROM transactions t
INNER JOIN accounts a
    ON t.AccountID = a.AccountID
INNER JOIN customers c
    ON a.CustomerID = c.CustomerID
ORDER BY t.TransactionDate DESC
LIMIT 20;


-- QUERY 5: Transactions With Account and Branch Details

SELECT
    t.TransactionID,
    a.AccountID,
    a.AccountType,
    b.BranchName,
    t.TransactionType,
    t.Amount
FROM transactions t
INNER JOIN accounts a
    ON t.AccountID = a.AccountID
INNER JOIN branches b
    ON a.BranchID = b.BranchID
LIMIT 20;


-- QUERY 6: Customer Wise Total Transaction Amount

SELECT
    c.CustomerID,
    c.CustomerName,
    COUNT(t.TransactionID) AS TotalTransactions,
    SUM(t.Amount) AS TotalTransactionAmount
FROM customers c
INNER JOIN accounts a
    ON c.CustomerID = a.CustomerID
INNER JOIN transactions t
    ON a.AccountID = t.AccountID
GROUP BY
    c.CustomerID,
    c.CustomerName
ORDER BY TotalTransactionAmount DESC
LIMIT 20;


-- QUERY 7: Branch Wise Customer Count and Transaction Amount

SELECT
    b.BranchID,
    b.BranchName,
    COUNT(DISTINCT c.CustomerID) AS TotalCustomers,
    COUNT(t.TransactionID) AS TotalTransactions,
    SUM(t.Amount) AS TotalTransactionAmount
FROM branches b
INNER JOIN accounts a
    ON b.BranchID = a.BranchID
INNER JOIN customers c
    ON a.CustomerID = c.CustomerID
INNER JOIN transactions t
    ON a.AccountID = t.AccountID
GROUP BY
    b.BranchID,
    b.BranchName
ORDER BY TotalTransactionAmount DESC;


-- QUERY 8: All Customers and Their Loan Details

SELECT
    c.CustomerID,
    c.CustomerName,
    l.LoanID,
    l.LoanType,
    l.LoanAmount,
    l.LoanStatus
FROM customers c
LEFT JOIN loans l
    ON c.CustomerID = l.CustomerID
ORDER BY c.CustomerID;


-- QUERY 9: Customers With Their Card Details

SELECT
    c.CustomerID,
    c.CustomerName,
    cd.CardID,
    cd.CardType,
    cd.CardStatus,
    cd.CreditLimit
FROM customers c
INNER JOIN cards cd
    ON c.CustomerID = cd.CustomerID
ORDER BY c.CustomerID;


-- QUERY 10: Customer, Account, Loan and Branch Analysis

SELECT
    c.CustomerID,
    c.CustomerName,
    a.AccountID,
    a.AccountType,
    b.BranchName,
    l.LoanID,
    l.LoanType,
    l.LoanAmount,
    l.LoanStatus
FROM customers c
INNER JOIN accounts a
    ON c.CustomerID = a.CustomerID
INNER JOIN branches b
    ON a.BranchID = b.BranchID
INNER JOIN loans l
    ON c.CustomerID = l.CustomerID
    AND a.AccountID = l.AccountID
LIMIT 50;
