USE banking_financial_analytics;
-- =====================================================
-- BANKING & FINANCIAL ANALYTICS
-- STEP 6.7: CTE (COMMON TABLE EXPRESSIONS) ANALYSIS
-- =====================================================


-- QUERY 1: Account-wise Transaction Summary
-- Business Question:
-- Har account ke total transactions aur transaction amount kya hain?

WITH AccountSummary AS (
    SELECT
        AccountID,
        COUNT(TransactionID) AS TotalTransactions,
        SUM(Amount) AS TotalTransactionAmount
    FROM transactions
    GROUP BY AccountID
)
SELECT
    AccountID,
    TotalTransactions,
    TotalTransactionAmount
FROM AccountSummary
ORDER BY TotalTransactionAmount DESC;


-- QUERY 2: Customer-wise Total Account Balance
-- Business Question:
-- Har customer ke paas total kitna account balance hai?

WITH CustomerBalance AS (
    SELECT
        CustomerID,
        COUNT(AccountID) AS TotalAccounts,
        SUM(CurrentBalance) AS TotalBalance
    FROM accounts
    GROUP BY CustomerID
)
SELECT
    CustomerID,
    TotalAccounts,
    TotalBalance
FROM CustomerBalance
ORDER BY TotalBalance DESC;


-- QUERY 3: Monthly Transaction Analysis
-- Business Question:
-- Har month mein kitne transactions aur kitna amount tha?

WITH MonthlySummary AS (
    SELECT
        YEAR(TransactionDate) AS TransactionYear,
        MONTH(TransactionDate) AS MonthNumber,
        DATE_FORMAT(TransactionDate, '%Y-%m') AS TransactionMonth,
        COUNT(TransactionID) AS TotalTransactions,
        SUM(Amount) AS TotalAmount
    FROM transactions
    GROUP BY
        YEAR(TransactionDate),
        MONTH(TransactionDate),
        DATE_FORMAT(TransactionDate, '%Y-%m')
)
SELECT
    TransactionYear,
    MonthNumber,
    TransactionMonth,
    TotalTransactions,
    TotalAmount
FROM MonthlySummary
ORDER BY TransactionYear, MonthNumber;


-- QUERY 4: Transaction Status Summary
-- Business Question:
-- Successful, Failed aur Reversed transactions ka analysis kya hai?

WITH StatusSummary AS (
    SELECT
        TransactionStatus,
        COUNT(TransactionID) AS TotalTransactions,
        SUM(Amount) AS TotalAmount,
        AVG(Amount) AS AverageAmount
    FROM transactions
    GROUP BY TransactionStatus
)
SELECT
    TransactionStatus,
    TotalTransactions,
    TotalAmount,
    AverageAmount
FROM StatusSummary
ORDER BY TotalTransactions DESC;


-- QUERY 5: Branch-wise Transaction Performance
-- Business Question:
-- Har branch se kitne transactions aur kitna amount process hua?

WITH AccountTransactions AS (
    SELECT
        AccountID,
        COUNT(TransactionID) AS TotalTransactions,
        SUM(Amount) AS TotalTransactionAmount
    FROM transactions
    GROUP BY AccountID
)
SELECT
    b.BranchID,
    b.BranchName,
    b.City,
    COUNT(DISTINCT a.AccountID) AS TotalAccounts,
    SUM(COALESCE(at.TotalTransactions, 0)) AS TotalTransactions,
    SUM(COALESCE(at.TotalTransactionAmount, 0)) AS TotalAmount
FROM branches b
LEFT JOIN accounts a
    ON b.BranchID = a.BranchID
LEFT JOIN AccountTransactions at
    ON a.AccountID = at.AccountID
GROUP BY
    b.BranchID,
    b.BranchName,
    b.City
ORDER BY TotalAmount DESC;


-- QUERY 6: Customer-wise Loan Summary
-- Business Question:
-- Har customer ke total loans aur loan amount kya hain?

WITH CustomerLoanSummary AS (
    SELECT
        CustomerID,
        COUNT(LoanID) AS TotalLoans,
        SUM(LoanAmount) AS TotalLoanAmount,
        AVG(InterestRate) AS AverageInterestRate
    FROM loans
    GROUP BY CustomerID
)
SELECT
    c.CustomerID,
    c.CustomerName,
    COALESCE(cls.TotalLoans, 0) AS TotalLoans,
    COALESCE(cls.TotalLoanAmount, 0) AS TotalLoanAmount,
    cls.AverageInterestRate
FROM customers c
LEFT JOIN CustomerLoanSummary cls
    ON c.CustomerID = cls.CustomerID
ORDER BY TotalLoanAmount DESC;


-- QUERY 7: Account Type-wise Balance Analysis
-- Business Question:
-- Savings, Current aur other account types mein
-- total aur average balance kitna hai?

WITH AccountTypeSummary AS (
    SELECT
        AccountType,
        COUNT(AccountID) AS TotalAccounts,
        SUM(CurrentBalance) AS TotalBalance,
        AVG(CurrentBalance) AS AverageBalance,
        MIN(CurrentBalance) AS MinimumBalance,
        MAX(CurrentBalance) AS MaximumBalance
    FROM accounts
    GROUP BY AccountType
)
SELECT
    AccountType,
    TotalAccounts,
    TotalBalance,
    AverageBalance,
    MinimumBalance,
    MaximumBalance
FROM AccountTypeSummary
ORDER BY TotalBalance DESC;


-- QUERY 8: Accounts Above Average Balance
-- Business Question:
-- Kaunse accounts ka balance overall average
-- account balance se zyada hai?

WITH AverageBalance AS (
    SELECT
        AVG(CurrentBalance) AS AvgAccountBalance
    FROM accounts
)
SELECT
    a.AccountID,
    a.CustomerID,
    a.AccountType,
    a.CurrentBalance,
    ab.AvgAccountBalance
FROM accounts a
CROSS JOIN AverageBalance ab
WHERE a.CurrentBalance > ab.AvgAccountBalance
ORDER BY a.CurrentBalance DESC;


-- QUERY 9: Customers Above Average Customer Balance
-- Business Question:
-- Kin customers ka combined account balance
-- average customer-level balance se zyada hai?

WITH CustomerBalances AS (
    SELECT
        CustomerID,
        SUM(CurrentBalance) AS TotalBalance
    FROM accounts
    GROUP BY CustomerID
),
AverageCustomerBalance AS (
    SELECT
        AVG(TotalBalance) AS AverageBalance
    FROM CustomerBalances
)
SELECT
    cb.CustomerID,
    cb.TotalBalance,
    acb.AverageBalance
FROM CustomerBalances cb
CROSS JOIN AverageCustomerBalance acb
WHERE cb.TotalBalance > acb.AverageBalance
ORDER BY cb.TotalBalance DESC;


-- QUERY 10: Customers Having Multiple Accounts
-- Business Question:
-- Kaunse customers ke paas ek se zyada accounts hain?

WITH CustomerAccountSummary AS (
    SELECT
        CustomerID,
        COUNT(AccountID) AS TotalAccounts
    FROM accounts
    GROUP BY CustomerID
)
SELECT
    c.CustomerID,
    c.CustomerName,
    cas.TotalAccounts
FROM customers c
INNER JOIN CustomerAccountSummary cas
    ON c.CustomerID = cas.CustomerID
WHERE cas.TotalAccounts > 1
ORDER BY cas.TotalAccounts DESC, c.CustomerID;


-- =====================================================
-- END OF STEP 6.7: CTE ANALYSIS
-- =====================================================
