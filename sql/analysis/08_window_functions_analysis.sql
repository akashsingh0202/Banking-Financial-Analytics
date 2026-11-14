USE banking_financial_analytics;
-- ==========================================================
-- BANKING & FINANCIAL ANALYTICS
-- STEP 6.8: WINDOW FUNCTIONS ANALYSIS
-- MySQL 8.0+
-- ==========================================================


-- QUERY 1: Overall Bank Account Balance
-- Concept: OVER()
-- Business Question:
-- Har account ke saath total bank account balance dikhao.

SELECT
    AccountID,
    CustomerID,
    AccountType,
    CurrentBalance,

    SUM(CurrentBalance) OVER() AS BankTotalBalance

FROM accounts
ORDER BY CurrentBalance DESC;


-- QUERY 2: Account Type-wise Balance Analysis
-- Concept: PARTITION BY
-- Business Question:
-- Har account type ka total aur average balance kya hai?

SELECT
    AccountID,
    CustomerID,
    AccountType,
    CurrentBalance,

    SUM(CurrentBalance) OVER(
        PARTITION BY AccountType
    ) AS AccountTypeTotalBalance,

    AVG(CurrentBalance) OVER(
        PARTITION BY AccountType
    ) AS AccountTypeAverageBalance

FROM accounts
ORDER BY AccountType, CurrentBalance DESC;


-- QUERY 3: Customer-wise Account Ranking
-- Concept: ROW_NUMBER()
-- Business Question:
-- Har customer ka highest balance account kaunsa hai?

SELECT
    AccountID,
    CustomerID,
    AccountType,
    CurrentBalance,

    ROW_NUMBER() OVER(
        PARTITION BY CustomerID
        ORDER BY CurrentBalance DESC, AccountID
    ) AS AccountRank

FROM accounts
ORDER BY CustomerID, AccountRank;


-- QUERY 4: Top 3 Accounts in Every Branch
-- Concept: ROW_NUMBER() + PARTITION BY + JOIN
-- Business Question:
-- Har branch ke top 3 highest balance accounts kaunse hain?

WITH BranchAccountRanking AS (
    SELECT
        a.AccountID,
        a.CustomerID,
        a.BranchID,
        a.AccountType,
        a.CurrentBalance,

        ROW_NUMBER() OVER(
            PARTITION BY a.BranchID
            ORDER BY a.CurrentBalance DESC, a.AccountID
        ) AS BranchRank

    FROM accounts a
)
SELECT
    b.BranchID,
    b.BranchName,
    bar.AccountID,
    bar.CustomerID,
    bar.AccountType,
    bar.CurrentBalance,
    bar.BranchRank

FROM BranchAccountRanking bar
INNER JOIN branches b
    ON bar.BranchID = b.BranchID

WHERE bar.BranchRank <= 3

ORDER BY b.BranchID, bar.BranchRank;


-- QUERY 5: Transaction Ranking by Transaction Type
-- Concept: RANK()
-- Business Question:
-- Har transaction type mein highest amount wale
-- transactions ki ranking kya hai?

SELECT
    TransactionID,
    AccountID,
    TransactionType,
    Amount,

    RANK() OVER(
        PARTITION BY TransactionType
        ORDER BY Amount DESC
    ) AS TransactionRank

FROM transactions
ORDER BY TransactionType, TransactionRank;


-- QUERY 6: Loan Ranking by Loan Type
-- Concept: DENSE_RANK()
-- Business Question:
-- Har loan type mein highest loan amounts ki ranking kya hai?

SELECT
    LoanID,
    CustomerID,
    LoanType,
    LoanAmount,

    DENSE_RANK() OVER(
        PARTITION BY LoanType
        ORDER BY LoanAmount DESC
    ) AS LoanRank

FROM loans
ORDER BY LoanType, LoanRank;


-- QUERY 7: Top 10 Customers by Total Account Balance
-- Concept: CTE + DENSE_RANK()
-- Business Question:
-- Total account balance ke basis par top 10 customers kaun hain?

WITH CustomerBalances AS (
    SELECT
        CustomerID,
        SUM(CurrentBalance) AS TotalBalance
    FROM accounts
    GROUP BY CustomerID
),
CustomerRanking AS (
    SELECT
        CustomerID,
        TotalBalance,

        DENSE_RANK() OVER(
            ORDER BY TotalBalance DESC
        ) AS CustomerRank

    FROM CustomerBalances
)
SELECT
    CustomerID,
    TotalBalance,
    CustomerRank

FROM CustomerRanking
WHERE CustomerRank <= 10
ORDER BY CustomerRank;


-- QUERY 8: Latest Transaction of Every Account
-- Concept: ROW_NUMBER() + ORDER BY DESC
-- Business Question:
-- Har account ka latest transaction kaunsa hai?

WITH LatestTransactions AS (
    SELECT
        TransactionID,
        AccountID,
        TransactionDate,
        TransactionType,
        Amount,
        TransactionStatus,

        ROW_NUMBER() OVER(
            PARTITION BY AccountID
            ORDER BY TransactionDate DESC, TransactionID DESC
        ) AS RowNum

    FROM transactions
)
SELECT
    TransactionID,
    AccountID,
    TransactionDate,
    TransactionType,
    Amount,
    TransactionStatus

FROM LatestTransactions
WHERE RowNum = 1
ORDER BY TransactionDate DESC;


-- QUERY 9: Account-wise Running Transaction Total
-- Concept: SUM() OVER() + ROWS BETWEEN
-- Business Question:
-- Har account ke transactions ka cumulative amount kya hai?

SELECT
    TransactionID,
    AccountID,
    TransactionDate,
    TransactionType,
    Amount,

    SUM(Amount) OVER(
        PARTITION BY AccountID
        ORDER BY TransactionDate, TransactionID
        ROWS BETWEEN UNBOUNDED PRECEDING
        AND CURRENT ROW
    ) AS RunningTotal

FROM transactions
ORDER BY AccountID, TransactionDate, TransactionID;


-- QUERY 10: Year-wise Running Transaction Amount
-- Concept: PARTITION BY + Running Total
-- Business Question:
-- Har year ke andar cumulative transaction amount
-- kaise increase hua?

SELECT
    TransactionID,
    TransactionDate,
    YEAR(TransactionDate) AS TransactionYear,
    TransactionType,
    Amount,

    SUM(Amount) OVER(
        PARTITION BY YEAR(TransactionDate)
        ORDER BY TransactionDate, TransactionID
        ROWS BETWEEN UNBOUNDED PRECEDING
        AND CURRENT ROW
    ) AS YearlyRunningTotal

FROM transactions
ORDER BY TransactionDate, TransactionID;


-- ==========================================================
-- END OF STEP 6.8: WINDOW FUNCTIONS ANALYSIS
-- ==========================================================
