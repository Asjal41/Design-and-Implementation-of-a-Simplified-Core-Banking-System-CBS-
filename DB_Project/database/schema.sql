-- Core Banking System Database Schema
-- Author: Database Project Team
-- Date: December 4, 2025

-- Drop existing tables if they exist
DROP TABLE IF EXISTS AuditLog;
DROP TABLE IF EXISTS [Transaction];
DROP TABLE IF EXISTS Account;
DROP TABLE IF EXISTS Customer;

-- ============================================
-- Customer Table
-- Stores customer information
-- ============================================
CREATE TABLE Customer (
    CustomerID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name VARCHAR(100) NOT NULL,
    CNIC VARCHAR(13) UNIQUE NOT NULL CHECK(LENGTH(CNIC) = 13 AND CNIC GLOB '[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]'),
    Contact VARCHAR(11) NOT NULL CHECK(LENGTH(Contact) = 11 AND Contact GLOB '[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]'),
    Address VARCHAR(200),
    Email VARCHAR(100),
    DateJoined DATETIME DEFAULT CURRENT_TIMESTAMP,
    Status VARCHAR(20) DEFAULT 'Active' CHECK(Status IN ('Active', 'Inactive', 'Suspended'))
);

-- ============================================
-- Account Table
-- Stores account details linked to customers
-- ============================================
CREATE TABLE Account (
    AccountNo INTEGER PRIMARY KEY AUTOINCREMENT,
    CustomerID INTEGER NOT NULL,
    AccountType VARCHAR(20) NOT NULL CHECK(AccountType IN ('Savings', 'Current', 'Fixed')),
    Balance DECIMAL(15, 2) DEFAULT 0.00 CHECK(Balance >= 0),
    Status VARCHAR(20) DEFAULT 'Active' CHECK(Status IN ('Active', 'Inactive', 'Frozen')),
    DateOpened DATETIME DEFAULT CURRENT_TIMESTAMP,
    LastTransaction DATETIME,
    FOREIGN KEY (CustomerID) REFERENCES Customer(CustomerID) ON DELETE CASCADE
);

-- ============================================
-- Transaction Table
-- Records all banking transactions
-- ============================================
CREATE TABLE [Transaction] (
    TransID INTEGER PRIMARY KEY AUTOINCREMENT,
    FromAccount INTEGER,
    ToAccount INTEGER,
    Amount DECIMAL(15, 2) NOT NULL CHECK(Amount > 0),
    TransactionType VARCHAR(20) NOT NULL CHECK(TransactionType IN ('Deposit', 'Withdrawal', 'Transfer')),
    DateTime DATETIME DEFAULT CURRENT_TIMESTAMP,
    Description VARCHAR(200),
    Status VARCHAR(20) DEFAULT 'Completed' CHECK(Status IN ('Completed', 'Failed', 'Pending')),
    FOREIGN KEY (FromAccount) REFERENCES Account(AccountNo),
    FOREIGN KEY (ToAccount) REFERENCES Account(AccountNo)
);

-- ============================================
-- AuditLog Table
-- Tracks all database operations for security
-- ============================================
CREATE TABLE AuditLog (
    LogID INTEGER PRIMARY KEY AUTOINCREMENT,
    Operation VARCHAR(50) NOT NULL,
    TableAffected VARCHAR(50) NOT NULL,
    RecordID INTEGER,
    UserAction VARCHAR(100),
    OldValue TEXT,
    NewValue TEXT,
    DateTime DATETIME DEFAULT CURRENT_TIMESTAMP,
    Status VARCHAR(20) DEFAULT 'Success' CHECK(Status IN ('Success', 'Failed', 'Rollback'))
);

-- ============================================
-- Indexes for Performance Optimization
-- ============================================
CREATE INDEX idx_customer_cnic ON Customer(CNIC);
CREATE INDEX idx_account_customer ON Account(CustomerID);
CREATE INDEX idx_transaction_from ON [Transaction](FromAccount);
CREATE INDEX idx_transaction_to ON [Transaction](ToAccount);
CREATE INDEX idx_transaction_date ON [Transaction](DateTime);
CREATE INDEX idx_audit_table ON AuditLog(TableAffected);
CREATE INDEX idx_audit_date ON AuditLog(DateTime);

-- ============================================
-- Views for Common Queries
-- ============================================

-- View: Customer Account Summary
CREATE VIEW vw_CustomerAccountSummary AS
SELECT 
    c.CustomerID,
    c.Name,
    c.CNIC,
    c.Contact,
    COUNT(a.AccountNo) AS TotalAccounts,
    SUM(a.Balance) AS TotalBalance,
    c.Status AS CustomerStatus
FROM Customer c
LEFT JOIN Account a ON c.CustomerID = a.CustomerID
GROUP BY c.CustomerID, c.Name, c.CNIC, c.Contact, c.Status;

-- View: Account Transaction History
CREATE VIEW vw_AccountTransactionHistory AS
SELECT 
    t.TransID,
    t.FromAccount,
    t.ToAccount,
    t.Amount,
    t.TransactionType,
    t.DateTime,
    t.Description,
    t.Status
FROM [Transaction] t
ORDER BY t.DateTime DESC;

-- View: Recent Audit Logs
CREATE VIEW vw_RecentAuditLogs AS
SELECT 
    LogID,
    Operation,
    TableAffected,
    RecordID,
    UserAction,
    DateTime,
    Status
FROM AuditLog
ORDER BY DateTime DESC
LIMIT 100;

