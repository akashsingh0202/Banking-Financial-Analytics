
-- =========================================
-- BANKING FINANCIAL ANALYTICS
-- STEP 6.2: BANKING KPI ANALYSIS
-- =========================================

USE banking_financial_analytics;


-- 1. TOTAL TRANSACTION COUNT

SELECT
    COUNT(*) AS Total_Transactions
FROM transactions;


-- 2. TOTAL TRANSACTION AMOUNT

SELECT
    SUM(Amount) AS Total_Transaction_Amount
FROM transactions;


-- 3. AVERAGE TRANSACTION AMOUNT

SELECT
    ROUND(AVG(Amount), 2) AS Average_Transaction_Amount
FROM transactions;


-- 4. MINIMUM AND MAXIMUM TRANSACTION

SELECT
    MIN(Amount) AS Minimum_Transaction,
    MAX(Amount) AS Maximum_Transaction
FROM transactions;


-- 5. TRANSACTION COUNT BY TYPE

SELECT
    TransactionType,
    COUNT(*) AS Total_Transactions
FROM transactions
GROUP BY TransactionType
ORDER BY Total_Transactions DESC;


-- 6. TRANSACTION AMOUNT BY TYPE

SELECT
    TransactionType,
    SUM(Amount) AS Total_Amount
FROM transactions
GROUP BY TransactionType
ORDER BY Total_Amount DESC;


-- 7. TRANSACTION STATUS ANALYSIS

SELECT
    TransactionStatus,
    COUNT(*) AS Total_Transactions
FROM transactions
GROUP BY TransactionStatus
ORDER BY Total_Transactions DESC;


-- 8. TRANSACTION CHANNEL ANALYSIS

SELECT
    Channel,
    COUNT(*) AS Total_Transactions,
    ROUND(SUM(Amount), 2) AS Total_Amount
FROM transactions
GROUP BY Channel
ORDER BY Total_Transactions DESC;


-- 9. MONTHLY TRANSACTION ANALYSIS

SELECT
    YEAR(TransactionDate) AS Transaction_Year,
    MONTH(TransactionDate) AS Transaction_Month,
    COUNT(*) AS Total_Transactions,
    ROUND(SUM(Amount), 2) AS Total_Amount
FROM transactions
GROUP BY
    YEAR(TransactionDate),
    MONTH(TransactionDate)
ORDER BY
    Transaction_Year,
    Transaction_Month;


-- 10. SUCCESSFUL TRANSACTION ANALYSIS

SELECT
    COUNT(*) AS Successful_Transactions,
    ROUND(SUM(Amount), 2) AS Successful_Transaction_Amount,
    ROUND(AVG(Amount), 2) AS Average_Successful_Amount
FROM transactions
WHERE TransactionStatus = 'Successful';
