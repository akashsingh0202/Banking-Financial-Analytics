USE banking_financial_analytics;


-- ==========================================================
-- BANKING & FINANCIAL ANALYTICS
-- STEP 6.10: FINAL SQL BUSINESS ANALYSIS
-- MySQL 8.0+
-- ==========================================================


-- QUERY 1: Overall Banking Performance
-- Business Question:
-- Bank ke overall customers, accounts aur transactions kitne hain?

SELECT
    (SELECT COUNT(*) FROM customers) AS TotalCustomers,
    (SELECT COUNT(*) FROM accounts) AS TotalAccounts,
    (SELECT COUNT(*) FROM transactions) AS TotalTransactions,
    (SELECT COUNT(*) FROM loans) AS TotalLoans,
    (SELECT COUNT(*) FROM cards) AS TotalCards;


-- QUERY 2: Customer Segment-wise Account Balance
-- Business Question:
-- Har customer segment ka total aur average balance kitna hai?

SELECT
    c.CustomerSegment,
    COUNT(DISTINCT c.CustomerID) AS TotalCustomers,
    COUNT(a.AccountID) AS TotalAccounts,
    ROUND(SUM(a.CurrentBalance), 2) AS TotalBalance,
    ROUND(AVG(a.CurrentBalance), 2) AS AverageBalance

FROM customers c
INNER JOIN accounts a
    ON c.CustomerID = a.CustomerID

GROUP BY c.CustomerSegment
ORDER BY TotalBalance DESC;


-- QUERY 3: Branch-wise Transaction Performance
-- Business Question:
-- Har branch mein kitne transactions hue aur
-- total successful transaction amount kitna hai?

SELECT
    b.BranchID,
    b.BranchName,
    b.City,
    b.Region,
    COUNT(t.TransactionID) AS TotalTransactions,
    ROUND(SUM(t.Amount), 2) AS TotalTransactionAmount,
    ROUND(AVG(t.Amount), 2) AS AverageTransactionAmount

FROM branches b
INNER JOIN accounts a
    ON b.BranchID = a.BranchID
INNER JOIN transactions t
    ON a.AccountID = t.AccountID

WHERE t.TransactionStatus = 'Successful'

GROUP BY
    b.BranchID,
    b.BranchName,
    b.City,
    b.Region

ORDER BY TotalTransactionAmount DESC;


-- QUERY 4: Top 10 Customers by Total Account Balance
-- Business Question:
-- Sabse zyada combined account balance kin customers ka hai?

SELECT
    c.CustomerID,
    c.CustomerName,
    c.CustomerSegment,
    COUNT(a.AccountID) AS TotalAccounts,
    ROUND(SUM(a.CurrentBalance), 2) AS TotalBalance

FROM customers c
INNER JOIN accounts a
    ON c.CustomerID = a.CustomerID

GROUP BY
    c.CustomerID,
    c.CustomerName,
    c.CustomerSegment

ORDER BY TotalBalance DESC
LIMIT 10;


-- QUERY 5: Top 10 Branches by Transaction Amount
-- Business Question:
-- Kaunsi 10 branches sabse zyada successful
-- transaction amount handle karti hain?

SELECT
    b.BranchID,
    b.BranchName,
    b.State,
    b.Region,
    COUNT(t.TransactionID) AS TotalTransactions,
    ROUND(SUM(t.Amount), 2) AS TotalTransactionAmount

FROM branches b
INNER JOIN accounts a
    ON b.BranchID = a.BranchID
INNER JOIN transactions t
    ON a.AccountID = t.AccountID

WHERE t.TransactionStatus = 'Successful'

GROUP BY
    b.BranchID,
    b.BranchName,
    b.State,
    b.Region

ORDER BY TotalTransactionAmount DESC
LIMIT 10;


-- QUERY 6: Monthly Successful Transaction Trends
-- Business Question:
-- Har month transaction volume aur amount ka trend kya hai?

SELECT
    YEAR(TransactionDate) AS TransactionYear,
    MONTH(TransactionDate) AS MonthNumber,
    DATE_FORMAT(TransactionDate, '%Y-%m') AS TransactionMonth,
    COUNT(TransactionID) AS TotalTransactions,
    ROUND(SUM(Amount), 2) AS TotalAmount,
    ROUND(AVG(Amount), 2) AS AverageAmount

FROM transactions

WHERE TransactionStatus = 'Successful'

GROUP BY
    YEAR(TransactionDate),
    MONTH(TransactionDate),
    DATE_FORMAT(TransactionDate, '%Y-%m')

ORDER BY TransactionYear, MonthNumber;


-- QUERY 7: Transaction Status Analysis
-- Business Question:
-- Successful, Failed aur Reversed transactions
-- ka count aur amount kitna hai?

SELECT
    TransactionStatus,
    COUNT(TransactionID) AS TotalTransactions,
    ROUND(SUM(Amount), 2) AS TotalAmount,
    ROUND(
        COUNT(TransactionID) * 100.0 /
        (SELECT COUNT(*) FROM transactions),
        2
    ) AS Percentage

FROM transactions

GROUP BY TransactionStatus
ORDER BY TotalTransactions DESC;


-- QUERY 8: Loan Portfolio Analysis
-- Business Question:
-- Bank ke loan types aur unka financial portfolio kaisa hai?

SELECT
    LoanType,
    LoanStatus,
    COUNT(LoanID) AS TotalLoans,
    ROUND(SUM(LoanAmount), 2) AS TotalLoanAmount,
    ROUND(AVG(LoanAmount), 2) AS AverageLoanAmount,
    ROUND(AVG(InterestRate), 2) AS AverageInterestRate

FROM loans

GROUP BY LoanType, LoanStatus
ORDER BY TotalLoanAmount DESC;


-- QUERY 9: Credit Card Portfolio Analysis
-- Business Question:
-- Card types, status aur credit limit ka distribution kya hai?

SELECT
    CardType,
    CardStatus,
    COUNT(CardID) AS TotalCards,
    ROUND(SUM(CreditLimit), 2) AS TotalCreditLimit,
    ROUND(AVG(CreditLimit), 2) AS AverageCreditLimit

FROM cards

GROUP BY CardType, CardStatus
ORDER BY TotalCreditLimit DESC;


-- QUERY 10: High-value Accounts
-- Business Question:
-- Average account balance se zyada balance
-- kin accounts mein hai?

SELECT
    AccountID,
    CustomerID,
    AccountType,
    AccountStatus,
    CurrentBalance

FROM accounts

WHERE CurrentBalance > (
    SELECT AVG(CurrentBalance)
    FROM accounts
)

ORDER BY CurrentBalance DESC
LIMIT 20;


-- QUERY 11: Customers with Multiple Banking Products
-- Business Question:
-- Har customer ke paas kitne accounts, loans aur cards hain?

WITH AccountSummary AS (
    SELECT
        CustomerID,
        COUNT(AccountID) AS TotalAccounts
    FROM accounts
    GROUP BY CustomerID
),
LoanSummary AS (
    SELECT
        CustomerID,
        COUNT(LoanID) AS TotalLoans
    FROM loans
    GROUP BY CustomerID
),
CardSummary AS (
    SELECT
        CustomerID,
        COUNT(CardID) AS TotalCards
    FROM cards
    GROUP BY CustomerID
)
SELECT
    c.CustomerID,
    c.CustomerName,
    c.CustomerSegment,

    COALESCE(a.TotalAccounts, 0) AS TotalAccounts,
    COALESCE(l.TotalLoans, 0) AS TotalLoans,
    COALESCE(cd.TotalCards, 0) AS TotalCards

FROM customers c

LEFT JOIN AccountSummary a
    ON c.CustomerID = a.CustomerID

LEFT JOIN LoanSummary l
    ON c.CustomerID = l.CustomerID

LEFT JOIN CardSummary cd
    ON c.CustomerID = cd.CustomerID

WHERE
    COALESCE(a.TotalAccounts, 0) > 1
    OR COALESCE(l.TotalLoans, 0) > 0
    OR COALESCE(cd.TotalCards, 0) > 0

ORDER BY
    TotalAccounts DESC,
    TotalLoans DESC,
    TotalCards DESC;


-- QUERY 12: Final Banking KPI Summary
-- Business Question:
-- Management ko ek combined KPI summary kaise dikhayein?

SELECT
    (SELECT COUNT(*) FROM customers) AS TotalCustomers,

    (SELECT COUNT(*) FROM accounts) AS TotalAccounts,

    (SELECT ROUND(SUM(CurrentBalance), 2)
     FROM accounts) AS TotalAccountBalance,

    (SELECT COUNT(*)
     FROM transactions
     WHERE TransactionStatus = 'Successful')
     AS SuccessfulTransactions,

    (SELECT ROUND(SUM(Amount), 2)
     FROM transactions
     WHERE TransactionStatus = 'Successful')
     AS SuccessfulTransactionAmount,

    (SELECT COUNT(*)
     FROM loans) AS TotalLoans,

    (SELECT ROUND(SUM(LoanAmount), 2)
     FROM loans) AS TotalLoanPortfolio,

    (SELECT COUNT(*)
     FROM cards) AS TotalCards,

    (SELECT ROUND(SUM(CreditLimit), 2)
     FROM cards) AS TotalCreditLimit;


-- ==========================================================
-- END OF STEP 6.10
-- ==========================================================
