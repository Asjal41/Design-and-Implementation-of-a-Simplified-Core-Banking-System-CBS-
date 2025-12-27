# Core Banking System - Quick Reference Guide

## Getting Started

### Launch Application
```powershell
cd c:\Users\Asjal\Desktop\DB_Project
python run.py
```

## Sample Login Credentials

### Sample Customers
1. **Ahmed Ali** - CNIC: 35202-1234567-1, Contact: 0300-1234567
2. **Fatima Khan** - CNIC: 35202-2345678-2, Contact: 0301-2345678
3. **Hassan Raza** - CNIC: 35202-3456789-3, Contact: 0302-3456789

### Sample Accounts
- Account 1: Savings (Customer: Ahmed Ali)
- Account 2: Current (Customer: Ahmed Ali)
- Account 3: Savings (Customer: Fatima Khan)

## Module Overview

### 1. Customer Management Tab
**Purpose**: Register and manage customers

**Actions**:
- Register new customer (Name, CNIC, Contact required)
- Search customers by name or CNIC
- View all registered customers
- Check customer status

**Test Data Example**:
```
Name: John Doe
CNIC: 35202-1111111-1
Contact: 0300-1111111
Address: 123 Test Street, Karachi
Email: john.doe@email.com
```

### 2. Account Management Tab
**Purpose**: Create and manage bank accounts

**Actions**:
- Create new account for existing customer
- Select account type (Savings/Current/Fixed)
- Set initial balance
- View all accounts with customer details

**Test Data Example**:
```
Customer ID: 1
Account Type: Savings
Initial Balance: 10000.00
```

### 3. Transactions Tab

#### 3.1 Deposit Sub-tab
**Purpose**: Add money to accounts

**Test Scenarios**:
```
✓ Valid Deposit:
  Account: 1
  Amount: 5000
  Result: SUCCESS (COMMIT)

✗ Invalid Account:
  Account: 99999
  Amount: 1000
  Result: FAILED (ROLLBACK)
```

#### 3.2 Withdrawal Sub-tab
**Purpose**: Remove money from accounts

**Test Scenarios**:
```
✓ Valid Withdrawal:
  Account: 1
  Amount: 2000
  Result: SUCCESS (COMMIT)

✗ Insufficient Funds:
  Account: 1
  Amount: 999999
  Result: FAILED (ROLLBACK - No change)
```

#### 3.3 Transfer Sub-tab
**Purpose**: Transfer money between accounts

**Test Scenarios**:
```
✓ Valid Transfer:
  From Account: 1
  To Account: 2
  Amount: 1000
  Result: SUCCESS (Both accounts updated - COMMIT)

✗ Insufficient Funds:
  From Account: 1
  To Account: 2
  Amount: 999999
  Result: FAILED (Both unchanged - ROLLBACK)
```

**Special Feature**: Two transfer modes
- **Standard Transfer**: Regular atomic transfer
- **Transfer with Savepoint**: Demonstrates SAVEPOINT functionality

#### 3.4 History Sub-tab
**Purpose**: View transaction history

**Usage**:
```
Enter Account Number: 1
Click "View History"
Result: Shows all transactions for that account
```

### 4. Reports Tab
**Purpose**: View system statistics and analytics

**Information Displayed**:
- Customer statistics (Total, Active)
- Account statistics (By type, Total balance)
- Transaction statistics (By type, Volume)
- Audit log summary
- Top 5 accounts by balance

**Action**: Click "Generate Reports" to refresh data

### 5. TCL Demo Tab
**Purpose**: Demonstrate TCL commands in action

**Features**:
- Explanation of COMMIT, ROLLBACK, SAVEPOINT
- Live test scenarios
- Result display with detailed logs

**Action**: Click "Run TCL Tests" to execute all scenarios

## TCL Command Examples

### COMMIT Example (Deposit)
```sql
BEGIN TRANSACTION;
UPDATE Account SET Balance = Balance + 5000 WHERE AccountNo = 1;
INSERT INTO Transaction (...) VALUES (...);
COMMIT;  -- Changes saved permanently
```

### ROLLBACK Example (Withdrawal Error)
```sql
BEGIN TRANSACTION;
-- Check balance: 1000
-- Attempt withdrawal: 5000
-- Error: Insufficient funds
ROLLBACK;  -- All changes undone, balance remains 1000
```

### SAVEPOINT Example
```sql
BEGIN TRANSACTION;
INSERT INTO AuditLog (...);
SAVEPOINT sp1;
UPDATE Account SET Balance = ...;
-- If error: ROLLBACK TO sp1;
-- If success: RELEASE sp1;
COMMIT;
```

## Common Tasks

### Task 1: Register Customer and Create Account
1. Go to "Customer Management" tab
2. Fill in customer details
3. Click "Register Customer"
4. Note the Customer ID from success message
5. Go to "Account Management" tab
6. Enter Customer ID
7. Select Account Type
8. Enter Initial Balance
9. Click "Create Account"

### Task 2: Perform Deposit
1. Go to "Transactions" tab → "Deposit" sub-tab
2. Enter Account Number
3. Enter Amount
4. Enter Description (optional)
5. Click "Deposit"
6. Check result in the output box
7. Verify in "Reports" or "Account Management"

### Task 3: Transfer Money
1. Go to "Transactions" tab → "Transfer" sub-tab
2. Enter From Account Number
3. Enter To Account Number
4. Enter Amount
5. Enter Description (optional)
6. Click "Transfer (Standard)" or "Transfer (Savepoint)"
7. Check result showing both account balances

### Task 4: View Transaction History
1. Go to "Transactions" tab → "History" sub-tab
2. Enter Account Number
3. Click "View History"
4. Review all transactions in the table

### Task 5: Generate Reports
1. Go to "Reports" tab
2. Click "Generate Reports"
3. View comprehensive system statistics

## Error Messages and Solutions

### "Account not found"
**Cause**: Invalid account number
**Solution**: Check account number in "Account Management" tab

### "Insufficient balance"
**Cause**: Withdrawal/transfer amount exceeds available balance
**Solution**: Check balance in "Account Management" tab

### "CNIC already exists"
**Cause**: Attempting to register duplicate customer
**Solution**: Use different CNIC or search for existing customer

### "Customer ID not found"
**Cause**: Creating account for non-existent customer
**Solution**: Register customer first, then create account

## Database File Location

```
c:\Users\Asjal\Desktop\DB_Project\database\banking_system.db
```

### Reset Database
If you need to start fresh:
```powershell
Remove-Item c:\Users\Asjal\Desktop\DB_Project\database\banking_system.db
python run.py
```

## Keyboard Shortcuts

- **Tab**: Navigate between fields
- **Enter**: Submit form (when in input field)
- **Escape**: Close dialog boxes

## Tips for Testing TCL

1. **Test COMMIT**: Perform valid deposit, check balance updates
2. **Test ROLLBACK**: Try withdrawal with insufficient funds, verify no change
3. **Test Atomicity**: Attempt transfer with insufficient funds, verify both accounts unchanged
4. **Test SAVEPOINT**: Use "Transfer (Savepoint)" button, check logs

## Performance Notes

- Database size: Starts at ~100 KB
- Recommended max records: 10,000 customers, 50,000 transactions
- Response time: < 1 second for all operations
- GUI refresh: Automatic after each operation

## Backup Recommendations

Regular backup of database file:
```powershell
Copy-Item database\banking_system.db database\banking_system_backup_$(Get-Date -Format 'yyyyMMdd').db
```

## Support

For issues or questions:
1. Check README.md for detailed documentation
2. Review FINAL_REPORT.md for comprehensive project info
3. Run test_suite.py to verify system functionality

## Quick Test Checklist

Before submission, verify:
- [ ] Can register new customer
- [ ] Can create new account
- [ ] Can deposit money (COMMIT works)
- [ ] Withdrawal fails with insufficient funds (ROLLBACK works)
- [ ] Transfer updates both accounts atomically
- [ ] Transfer fails cleanly when insufficient funds
- [ ] Transaction history displays correctly
- [ ] Reports generate successfully
- [ ] TCL demo runs without errors
- [ ] All audit logs recorded

---

**Happy Banking!** 🏦
