
-- =====================================================
-- BANKING & FINANCIAL ANALYTICS
-- STEP 6.3: GROUP BY AND HAVING ANALYSIS
-- =====================================================
USE banking_financial_analytics;

-- QUERY 1: Account Type Wise Analysis

SELECT
    AccountType,
    COUNT(*) AS TotalAccounts,
    SUM(CurrentBalance) AS TotalBalance,
    ROUND(AVG(CurrentBalance), 2) AS AverageBalance
FROM accounts
GROUP BY AccountType
ORDER BY TotalBalance DESC;


-- QUERY 2: Customer Segment Wise Analysis

SELECT
    CustomerSegment,
    COUNT(*) AS TotalCustomers,
    ROUND(AVG(Age), 2) AS AverageAge
FROM customers
GROUP BY CustomerSegment
ORDER BY TotalCustomers DESC;


-- QUERY 3: State Wise Customer Analysis

SELECT
    State,
    COUNT(*) AS TotalCustomers
FROM customers
GROUP BY State
ORDER BY TotalCustomers DESC;


-- QUERY 4: Transaction Type Wise Analysis

SELECT
    TransactionType,
    COUNT(*) AS TotalTransactions,
    SUM(Amount) AS TotalAmount,
    ROUND(AVG(Amount), 2) AS AverageAmount
FROM transactions
GROUP BY TransactionType
ORDER BY TotalAmount DESC;


-- QUERY 5: Transaction Status Wise Analysis

SELECT
    TransactionStatus,
    COUNT(*) AS TotalTransactions,
    SUM(Amount) AS TotalAmount
FROM transactions
GROUP BY TransactionStatus
ORDER BY TotalTransactions DESC;


-- QUERY 6: Channels With More Than 15000 Transactions

SELECT
    Channel,
    COUNT(*) AS TotalTransactions
FROM transactions
GROUP BY Channel
HAVING COUNT(*) > 15000
ORDER BY TotalTransactions DESC;


-- QUERY 7: Transaction Types With Total Amount Above 50 Million

SELECT
    TransactionType,
    SUM(Amount) AS TotalAmount
FROM transactions
GROUP BY TransactionType
HAVING SUM(Amount) > 50000000
ORDER BY TotalAmount DESC;


-- QUERY 8: Successful Transactions By Transaction Type

SELECT
    TransactionType,
    COUNT(*) AS SuccessfulTransactions,
    SUM(Amount) AS SuccessfulAmount
FROM transactions
WHERE TransactionStatus = 'Successful'
GROUP BY TransactionType
ORDER BY SuccessfulAmount DESC;


-- QUERY 9: Branch Wise Transaction Analysis

SELECT
    b.BranchID,
    b.BranchName,
    b.City,
    b.Region,
    COUNT(t.TransactionID) AS TotalTransactions,
    SUM(t.Amount) AS TotalTransactionAmount
FROM branches b
INNER JOIN accounts a
    ON b.BranchID = a.BranchID
INNER JOIN transactions t
    ON a.AccountID = t.AccountID
GROUP BY
    b.BranchID,
    b.BranchName,
    b.City,
    b.Region
ORDER BY TotalTransactionAmount DESC;


-- QUERY 10: Branches With More Than 2500 Transactions

SELECT
    b.BranchID,
    b.BranchName,
    COUNT(t.TransactionID) AS TotalTransactions
FROM branches b
INNER JOIN accounts a
    ON b.BranchID = a.BranchID
INNER JOIN transactions t
    ON a.AccountID = t.AccountID
GROUP BY
    b.BranchID,
    b.BranchName
HAVING COUNT(t.TransactionID) > 2500
ORDER BY TotalTransactions DESC;
