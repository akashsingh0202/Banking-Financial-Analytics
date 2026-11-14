
-- =========================================
-- BANKING FINANCIAL ANALYTICS
-- STEP 6.1: DATABASE EXPLORATION
-- =========================================

USE banking_financial_analytics;


-- 1. DISPLAY ALL TABLES

SHOW TABLES;


-- 2. CUSTOMERS COUNT

SELECT COUNT(*) AS Total_Customers
FROM customers;


-- 3. BRANCHES COUNT

SELECT COUNT(*) AS Total_Branches
FROM branches;


-- 4. ACCOUNTS COUNT

SELECT COUNT(*) AS Total_Accounts
FROM accounts;


-- 5. TRANSACTIONS COUNT

SELECT COUNT(*) AS Total_Transactions
FROM transactions;


-- 6. LOANS COUNT

SELECT COUNT(*) AS Total_Loans
FROM loans;


-- 7. CARDS COUNT

SELECT COUNT(*) AS Total_Cards
FROM cards;


-- 8. CUSTOMER TABLE STRUCTURE

DESCRIBE customers;


-- 9. ACCOUNT TABLE STRUCTURE

DESCRIBE accounts;


-- 10. TRANSACTION TABLE STRUCTURE

DESCRIBE transactions;
