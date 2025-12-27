-- Sample Data for Core Banking System
-- This file populates the database with test data

-- Insert Sample Customers
INSERT INTO Customer (Name, CNIC, Contact, Address, Email) VALUES
('Ahmed Ali', '3520212345671', '03001234567', '123 Main St, Karachi', 'ahmed.ali@email.com'),
('Fatima Khan', '3520223456782', '03012345678', '456 Park Ave, Lahore', 'fatima.khan@email.com'),
('Hassan Raza', '3520234567893', '03023456789', '789 Model Town, Islamabad', 'hassan.raza@email.com'),
('Ayesha Malik', '3520245678904', '03034567890', '321 Garden Rd, Karachi', 'ayesha.malik@email.com'),
('Usman Sheikh', '3520256789015', '03045678901', '654 DHA Phase 5, Lahore', 'usman.sheikh@email.com');

-- Insert Sample Accounts
INSERT INTO Account (CustomerID, AccountType, Balance) VALUES
(1, 'Savings', 50000.00),
(1, 'Current', 100000.00),
(2, 'Savings', 75000.00),
(3, 'Current', 200000.00),
(4, 'Savings', 30000.00),
(5, 'Fixed', 500000.00);

-- Insert Sample Transactions
INSERT INTO [Transaction] (FromAccount, ToAccount, Amount, TransactionType, Description, Status) VALUES
(NULL, 1, 50000.00, 'Deposit', 'Initial deposit', 'Completed'),
(NULL, 2, 100000.00, 'Deposit', 'Initial deposit', 'Completed'),
(NULL, 3, 75000.00, 'Deposit', 'Initial deposit', 'Completed'),
(NULL, 4, 200000.00, 'Deposit', 'Initial deposit', 'Completed'),
(NULL, 5, 30000.00, 'Deposit', 'Initial deposit', 'Completed'),
(NULL, 6, 500000.00, 'Deposit', 'Fixed deposit', 'Completed'),
(1, NULL, 5000.00, 'Withdrawal', 'ATM withdrawal', 'Completed'),
(2, 3, 25000.00, 'Transfer', 'Transfer to Fatima', 'Completed'),
(4, 1, 10000.00, 'Transfer', 'Transfer to Ahmed', 'Completed');

-- Insert Sample Audit Logs
INSERT INTO AuditLog (Operation, TableAffected, RecordID, UserAction, Status) VALUES
('INSERT', 'Customer', 1, 'Created customer Ahmed Ali', 'Success'),
('INSERT', 'Customer', 2, 'Created customer Fatima Khan', 'Success'),
('INSERT', 'Account', 1, 'Created savings account', 'Success'),
('INSERT', 'Transaction', 1, 'Deposit transaction completed', 'Success'),
('UPDATE', 'Account', 1, 'Balance updated after deposit', 'Success');

