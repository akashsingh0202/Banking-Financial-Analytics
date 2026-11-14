
USE banking_financial_analytics;

-- =========================================
-- 1. BRANCHES TABLE
-- =========================================

CREATE TABLE IF NOT EXISTS branches (
    BranchID VARCHAR(10) NOT NULL,
    BranchName VARCHAR(100),
    City VARCHAR(100),
    State VARCHAR(100),
    Region VARCHAR(50),
    BranchType VARCHAR(50),
    OpenedDate DATE,

    PRIMARY KEY (BranchID)
) ENGINE=InnoDB;


-- =========================================
-- 2. CUSTOMERS TABLE
-- =========================================

CREATE TABLE IF NOT EXISTS customers (
    CustomerID VARCHAR(15) NOT NULL,
    CustomerName VARCHAR(100),
    Age INT,
    Gender VARCHAR(20),
    City VARCHAR(100),
    State VARCHAR(100),
    CustomerSegment VARCHAR(50),
    JoinDate DATE,

    PRIMARY KEY (CustomerID)
) ENGINE=InnoDB;


-- =========================================
-- 3. ACCOUNTS TABLE
-- =========================================

CREATE TABLE IF NOT EXISTS accounts (
    AccountID VARCHAR(15) NOT NULL,
    CustomerID VARCHAR(15) NOT NULL,
    BranchID VARCHAR(10) NOT NULL,
    AccountType VARCHAR(50),
    OpeningDate DATE,
    AccountStatus VARCHAR(30),
    CurrentBalance DECIMAL(15,2),
    Currency VARCHAR(10),

    PRIMARY KEY (AccountID),

    CONSTRAINT fk_accounts_customers
        FOREIGN KEY (CustomerID)
        REFERENCES customers(CustomerID)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,

    CONSTRAINT fk_accounts_branches
        FOREIGN KEY (BranchID)
        REFERENCES branches(BranchID)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
) ENGINE=InnoDB;


-- =========================================
-- 4. TRANSACTIONS TABLE
-- =========================================

CREATE TABLE IF NOT EXISTS transactions (
    TransactionID VARCHAR(20) NOT NULL,
    AccountID VARCHAR(15) NOT NULL,
    TransactionDate DATE,
    TransactionType VARCHAR(50),
    Amount DECIMAL(15,2),
    TransactionStatus VARCHAR(30),
    Channel VARCHAR(50),
    ReferenceNumber VARCHAR(50),
    Description VARCHAR(255),

    PRIMARY KEY (TransactionID),

    CONSTRAINT fk_transactions_accounts
        FOREIGN KEY (AccountID)
        REFERENCES accounts(AccountID)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
) ENGINE=InnoDB;


-- =========================================
-- 5. LOANS TABLE
-- =========================================

CREATE TABLE IF NOT EXISTS loans (
    LoanID VARCHAR(15) NOT NULL,
    CustomerID VARCHAR(15) NOT NULL,
    AccountID VARCHAR(15) NOT NULL,
    BranchID VARCHAR(10) NOT NULL,
    LoanType VARCHAR(50),
    LoanAmount DECIMAL(15,2),
    InterestRate DECIMAL(5,2),
    TenureMonths INT,
    ApplicationDate DATE,
    LoanStatus VARCHAR(30),
    EMIAmount DECIMAL(15,2),

    PRIMARY KEY (LoanID),

    CONSTRAINT fk_loans_customers
        FOREIGN KEY (CustomerID)
        REFERENCES customers(CustomerID)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,

    CONSTRAINT fk_loans_accounts
        FOREIGN KEY (AccountID)
        REFERENCES accounts(AccountID)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,

    CONSTRAINT fk_loans_branches
        FOREIGN KEY (BranchID)
        REFERENCES branches(BranchID)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
) ENGINE=InnoDB;


-- =========================================
-- 6. CARDS TABLE
-- =========================================

CREATE TABLE IF NOT EXISTS cards (
    CardID VARCHAR(20) NOT NULL,
    CustomerID VARCHAR(15) NOT NULL,
    AccountID VARCHAR(15) NOT NULL,
    CardType VARCHAR(30),
    IssueDate DATE,
    ExpiryYear SMALLINT,
    CardStatus VARCHAR(30),
    CreditLimit DECIMAL(15,2),

    PRIMARY KEY (CardID),

    CONSTRAINT fk_cards_customers
        FOREIGN KEY (CustomerID)
        REFERENCES customers(CustomerID)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,

    CONSTRAINT fk_cards_accounts
        FOREIGN KEY (AccountID)
        REFERENCES accounts(AccountID)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
) ENGINE=InnoDB;


-- =========================================
-- 7. VERIFY TABLES
-- =========================================

SHOW TABLES;





SHOW CREATE TABLE branches;

SHOW CREATE TABLE customers;

SHOW CREATE TABLE accounts;

SHOW CREATE TABLE transactions;

SHOW CREATE TABLE loans;