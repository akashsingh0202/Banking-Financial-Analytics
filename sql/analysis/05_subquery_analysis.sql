
USE banking_financial_analytics;

-- =====================================================
-- PHASE 6.5: SUBQUERY ANALYSIS
-- =====================================================


-- 1. Accounts having balance greater than average balance

SELECT
    AccountID,
    CustomerID,
    AccountType,
    CurrentBalance
FROM accounts
WHERE CurrentBalance > (
    SELECT AVG(CurrentBalance)
    FROM accounts
)
ORDER BY CurrentBalance DESC;


-- 2. Loans having amount greater than average loan amount

SELECT
    LoanID,
    CustomerID,
    LoanType,
    LoanAmount,
    LoanStatus
FROM loans
WHERE LoanAmount > (
    SELECT AVG(LoanAmount)
    FROM loans
)
ORDER BY LoanAmount DESC;


-- 3. Transactions having amount greater than average transaction amount

SELECT
    TransactionID,
    AccountID,
    TransactionType,
    Amount,
    TransactionStatus
FROM transactions
WHERE Amount > (
    SELECT AVG(Amount)
    FROM transactions
)
ORDER BY Amount DESC;


-- 4. Customers who have at least one account (IN)

SELECT
    CustomerID,
    CustomerName,
    City,
    State,
    CustomerSegment
FROM customers
WHERE CustomerID IN (
    SELECT CustomerID
    FROM accounts
);


-- 5. Customers who do not have any loan (NOT EXISTS)

SELECT
    c.CustomerID,
    c.CustomerName,
    c.City,
    c.State
FROM customers AS c
WHERE NOT EXISTS (
    SELECT 1
    FROM loans AS l
    WHERE l.CustomerID = c.CustomerID
);


-- 6. Accounts that have no transactions (NOT EXISTS)

SELECT
    a.AccountID,
    a.CustomerID,
    a.AccountType,
    a.CurrentBalance
FROM accounts AS a
WHERE NOT EXISTS (
    SELECT 1
    FROM transactions AS t
    WHERE t.AccountID = a.AccountID
);


-- 7. Find transactions having the highest transaction amount

SELECT
    TransactionID,
    AccountID,
    TransactionDate,
    TransactionType,
    Amount
FROM transactions
WHERE Amount = (
    SELECT MAX(Amount)
    FROM transactions
);


-- 8. Customers whose total account balance is
-- greater than the average customer-level total balance

SELECT
    CustomerID,
    TotalBalance
FROM (
    SELECT
        CustomerID,
        SUM(CurrentBalance) AS TotalBalance
    FROM accounts
    GROUP BY CustomerID
) AS customer_balances
WHERE TotalBalance > (
    SELECT AVG(TotalBalance)
    FROM (
        SELECT
            CustomerID,
            SUM(CurrentBalance) AS TotalBalance
        FROM accounts
        GROUP BY CustomerID
    ) AS average_balances
)
ORDER BY TotalBalance DESC;


-- 9. Customers having more than one account
-- (Correlated Subquery)

SELECT
    c.CustomerID,
    c.CustomerName,
    c.City,
    c.State
FROM customers AS c
WHERE (
    SELECT COUNT(*)
    FROM accounts AS a
    WHERE a.CustomerID = c.CustomerID
) > 1;


-- 10. Loans whose amount is greater than
-- the average loan amount of their own loan type
-- (Correlated Subquery)

SELECT
    l.LoanID,
    l.CustomerID,
    l.LoanType,
    l.LoanAmount,
    l.LoanStatus
FROM loans AS l
WHERE l.LoanAmount > (
    SELECT AVG(l2.LoanAmount)
    FROM loans AS l2
    WHERE l2.LoanType = l.LoanType
)
ORDER BY l.LoanType, l.LoanAmount DESC;
