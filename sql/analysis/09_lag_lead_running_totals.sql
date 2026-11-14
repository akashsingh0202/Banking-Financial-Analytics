USE banking_financial_analytics;
-- ==========================================================
-- BANKING & FINANCIAL ANALYTICS
-- STEP 6.9: LAG, LEAD & RUNNING TOTALS
-- MySQL 8.0+
-- ==========================================================


-- QUERY 1: Monthly Transaction Comparison
-- Concept: LAG()
-- Business Question:
-- Current month aur previous month ke transaction amount
-- mein kya difference hai?

WITH MonthlyTransactions AS (
    SELECT
        YEAR(TransactionDate) AS TransactionYear,
        MONTH(TransactionDate) AS MonthNumber,
        DATE_FORMAT(TransactionDate, '%Y-%m') AS TransactionMonth,
        SUM(Amount) AS TotalAmount
    FROM transactions
    WHERE TransactionStatus = 'Successful'
    GROUP BY
        YEAR(TransactionDate),
        MONTH(TransactionDate),
        DATE_FORMAT(TransactionDate, '%Y-%m')
)
SELECT
    TransactionMonth,
    TotalAmount,

    LAG(TotalAmount) OVER(
        ORDER BY TransactionYear, MonthNumber
    ) AS PreviousMonthAmount,

    TotalAmount - LAG(TotalAmount) OVER(
        ORDER BY TransactionYear, MonthNumber
    ) AS AmountChange

FROM MonthlyTransactions
ORDER BY TransactionYear, MonthNumber;


-- QUERY 2: Next Month Transaction Analysis
-- Concept: LEAD()
-- Business Question:
-- Current month ke baad next month ka transaction amount
-- kitna hai?

WITH MonthlyTransactions AS (
    SELECT
        YEAR(TransactionDate) AS TransactionYear,
        MONTH(TransactionDate) AS MonthNumber,
        DATE_FORMAT(TransactionDate, '%Y-%m') AS TransactionMonth,
        SUM(Amount) AS TotalAmount
    FROM transactions
    WHERE TransactionStatus = 'Successful'
    GROUP BY
        YEAR(TransactionDate),
        MONTH(TransactionDate),
        DATE_FORMAT(TransactionDate, '%Y-%m')
)
SELECT
    TransactionMonth,
    TotalAmount,

    LEAD(TotalAmount) OVER(
        ORDER BY TransactionYear, MonthNumber
    ) AS NextMonthAmount

FROM MonthlyTransactions
ORDER BY TransactionYear, MonthNumber;


-- QUERY 3: Month-over-Month Growth Percentage
-- Concept: LAG() + Percentage Calculation
-- Business Question:
-- Har month transaction amount mein kitna percentage
-- increase ya decrease hua?

WITH MonthlyTransactions AS (
    SELECT
        YEAR(TransactionDate) AS TransactionYear,
        MONTH(TransactionDate) AS MonthNumber,
        DATE_FORMAT(TransactionDate, '%Y-%m') AS TransactionMonth,
        SUM(Amount) AS TotalAmount
    FROM transactions
    WHERE TransactionStatus = 'Successful'
    GROUP BY
        YEAR(TransactionDate),
        MONTH(TransactionDate),
        DATE_FORMAT(TransactionDate, '%Y-%m')
),
MonthlyComparison AS (
    SELECT
        TransactionYear,
        MonthNumber,
        TransactionMonth,
        TotalAmount,

        LAG(TotalAmount) OVER(
            ORDER BY TransactionYear, MonthNumber
        ) AS PreviousMonthAmount

    FROM MonthlyTransactions
)
SELECT
    TransactionMonth,
    TotalAmount,
    PreviousMonthAmount,

    TotalAmount - PreviousMonthAmount AS AmountChange,

    ROUND(
        (TotalAmount - PreviousMonthAmount)
        / NULLIF(PreviousMonthAmount, 0) * 100,
        2
    ) AS GrowthPercentage

FROM MonthlyComparison
ORDER BY TransactionYear, MonthNumber;


-- QUERY 4: Account-wise Transaction Running Total
-- Concept: SUM() OVER() + ROWS BETWEEN
-- Business Question:
-- Har account ka cumulative transaction amount kya hai?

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


-- QUERY 5: Daily Transaction Running Total
-- Concept: Daily Aggregation + Running Total
-- Business Question:
-- Har din ka cumulative transaction amount kya hai?

WITH DailyTransactions AS (
    SELECT
        TransactionDate,
        COUNT(TransactionID) AS TotalTransactions,
        SUM(Amount) AS DailyAmount
    FROM transactions
    WHERE TransactionStatus = 'Successful'
    GROUP BY TransactionDate
)
SELECT
    TransactionDate,
    TotalTransactions,
    DailyAmount,

    SUM(DailyAmount) OVER(
        ORDER BY TransactionDate
        ROWS BETWEEN UNBOUNDED PRECEDING
        AND CURRENT ROW
    ) AS RunningTotal

FROM DailyTransactions
ORDER BY TransactionDate;


-- QUERY 6: Customer-wise Transaction Comparison
-- Concept: LAG() + PARTITION BY
-- Business Question:
-- Har customer ke previous transaction ke comparison
-- mein current transaction amount kya hai?

WITH CustomerTransactionHistory AS (
    SELECT
        a.CustomerID,
        t.TransactionID,
        t.TransactionDate,
        t.Amount,

        LAG(t.Amount) OVER(
            PARTITION BY a.CustomerID
            ORDER BY t.TransactionDate, t.TransactionID
        ) AS PreviousTransactionAmount

    FROM transactions t
    INNER JOIN accounts a
        ON t.AccountID = a.AccountID
)
SELECT
    CustomerID,
    TransactionID,
    TransactionDate,
    Amount,
    PreviousTransactionAmount,

    Amount - PreviousTransactionAmount AS AmountDifference

FROM CustomerTransactionHistory
ORDER BY CustomerID, TransactionDate, TransactionID;


-- QUERY 7: Branch-wise Monthly Transaction Growth
-- Concept: Multiple CTEs + LAG() + JOIN
-- Business Question:
-- Har branch mein monthly transaction amount
-- previous month ke comparison mein kaise change hua?

WITH BranchMonthlyTransactions AS (
    SELECT
        a.BranchID,
        YEAR(t.TransactionDate) AS TransactionYear,
        MONTH(t.TransactionDate) AS MonthNumber,
        DATE_FORMAT(t.TransactionDate, '%Y-%m') AS TransactionMonth,
        SUM(t.Amount) AS TotalAmount

    FROM transactions t
    INNER JOIN accounts a
        ON t.AccountID = a.AccountID

    WHERE t.TransactionStatus = 'Successful'

    GROUP BY
        a.BranchID,
        YEAR(t.TransactionDate),
        MONTH(t.TransactionDate),
        DATE_FORMAT(t.TransactionDate, '%Y-%m')
),
BranchComparison AS (
    SELECT
        BranchID,
        TransactionYear,
        MonthNumber,
        TransactionMonth,
        TotalAmount,

        LAG(TotalAmount) OVER(
            PARTITION BY BranchID
            ORDER BY TransactionYear, MonthNumber
        ) AS PreviousMonthAmount

    FROM BranchMonthlyTransactions
)
SELECT
    bc.BranchID,
    b.BranchName,
    bc.TransactionMonth,
    bc.TotalAmount,
    bc.PreviousMonthAmount,

    bc.TotalAmount - bc.PreviousMonthAmount AS AmountChange

FROM BranchComparison bc
INNER JOIN branches b
    ON bc.BranchID = b.BranchID

ORDER BY bc.BranchID, bc.TransactionYear, bc.MonthNumber;


-- QUERY 8: Year-wise Running Transaction Amount
-- Concept: PARTITION BY + Running Total
-- Business Question:
-- Har year ke andar cumulative transaction amount kya hai?

WITH MonthlyTransactions AS (
    SELECT
        YEAR(TransactionDate) AS TransactionYear,
        MONTH(TransactionDate) AS MonthNumber,
        DATE_FORMAT(TransactionDate, '%Y-%m') AS TransactionMonth,
        SUM(Amount) AS MonthlyAmount

    FROM transactions
    WHERE TransactionStatus = 'Successful'

    GROUP BY
        YEAR(TransactionDate),
        MONTH(TransactionDate),
        DATE_FORMAT(TransactionDate, '%Y-%m')
)
SELECT
    TransactionYear,
    TransactionMonth,
    MonthlyAmount,

    SUM(MonthlyAmount) OVER(
        PARTITION BY TransactionYear
        ORDER BY MonthNumber
        ROWS BETWEEN UNBOUNDED PRECEDING
        AND CURRENT ROW
    ) AS YearlyRunningTotal

FROM MonthlyTransactions
ORDER BY TransactionYear, MonthNumber;


-- QUERY 9: Transaction Type-wise Previous Transaction
-- Concept: LAG() + PARTITION BY
-- Business Question:
-- Har transaction type ke previous transaction ke
-- comparison mein current amount kya hai?

SELECT
    TransactionID,
    TransactionDate,
    TransactionType,
    Amount,

    LAG(Amount) OVER(
        PARTITION BY TransactionType
        ORDER BY TransactionDate, TransactionID
    ) AS PreviousTransactionAmount

FROM transactions
ORDER BY TransactionType, TransactionDate, TransactionID;


-- QUERY 10: Top 10 Customers by Transaction Amount
-- Concept: CTE + Running Total + DENSE_RANK()
-- Business Question:
-- Total transaction amount ke basis par top 10 customers
-- kaun hain?

WITH CustomerTransactions AS (
    SELECT
        a.CustomerID,
        COUNT(t.TransactionID) AS TotalTransactions,
        SUM(t.Amount) AS TotalTransactionAmount

    FROM transactions t
    INNER JOIN accounts a
        ON t.AccountID = a.AccountID

    WHERE t.TransactionStatus = 'Successful'

    GROUP BY a.CustomerID
),
CustomerRanking AS (
    SELECT
        CustomerID,
        TotalTransactions,
        TotalTransactionAmount,

        DENSE_RANK() OVER(
            ORDER BY TotalTransactionAmount DESC
        ) AS CustomerRank

    FROM CustomerTransactions
)
SELECT
    CustomerID,
    TotalTransactions,
    TotalTransactionAmount,
    CustomerRank

FROM CustomerRanking
WHERE CustomerRank <= 10
ORDER BY CustomerRank;


-- ==========================================================
-- END OF STEP 6.9
-- ==========================================================
