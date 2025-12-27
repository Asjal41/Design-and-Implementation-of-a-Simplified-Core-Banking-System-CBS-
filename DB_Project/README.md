# Core Banking System

A comprehensive banking system implementation demonstrating Transaction Control Language (TCL) concepts with Python and SQLite, featuring a modern Tkinter GUI.

## 📋 Project Overview

This project demonstrates a simplified Core Banking System that manages essential banking operations through a centralized, secure database with proper transaction control using SQL's TCL commands (COMMIT, ROLLBACK, SAVEPOINT).

### Key Features

- **Customer Management**: Create and manage customer profiles
- **Account Management**: Handle multiple account types (Savings, Current, Fixed)
- **Transaction Processing**: Deposits, withdrawals, and transfers with full TCL support
- **Audit Trail**: Complete logging of all operations and transaction states
- **GUI Interface**: User-friendly Tkinter-based interface for all operations

## 🎯 Project Objectives

1. Demonstrate proper implementation of TCL commands in banking transactions
2. Ensure data integrity and consistency through atomic operations
3. Provide comprehensive audit logging for security and compliance
4. Create an intuitive user interface for banking operations

## 🗂️ Project Structure

```
DB_Project/
├── database/
│   ├── schema.sql              # Database schema definition
│   ├── sample_data.sql         # Sample data for testing
│   ├── db_manager.py           # Database and transaction managers
│   └── banking_system.db       # SQLite database (created automatically)
├── frontend/
│   └── banking_gui.py          # Tkinter GUI application
├── tests/
│   └── test_suite.py           # Comprehensive test suite
├── documentation/
│   └── (Reports and documentation)
└── README.md                   # This file
```

## 🏗️ Database Schema

### Entities

1. **Customer**
   - CustomerID (PK)
   - Name, CNIC, Contact, Address, Email
   - DateJoined, Status

2. **Account**
   - AccountNo (PK)
   - CustomerID (FK)
   - AccountType, Balance, Status
   - DateOpened, LastTransaction

3. **Transaction**
   - TransID (PK)
   - FromAccount (FK), ToAccount (FK)
   - Amount, TransactionType, DateTime
   - Description, Status

4. **AuditLog**
   - LogID (PK)
   - Operation, TableAffected, RecordID
   - UserAction, DateTime, Status

## 🔧 TCL Implementation

### Transaction Scenarios

1. **Deposit (COMMIT)**
   ```
   BEGIN TRANSACTION
   → Update Balance
   → COMMIT (Changes permanent)
   ```

2. **Withdrawal with Error (ROLLBACK)**
   ```
   BEGIN TRANSACTION
   → Check Balance
   → Insufficient Funds → ROLLBACK (No changes)
   ```

3. **Transfer (Atomic)**
   ```
   BEGIN TRANSACTION
   → Debit Sender
   → Credit Receiver
   → COMMIT (Both updated atomically)
   ```

4. **Savepoint Demo**
   ```
   BEGIN TRANSACTION
   → Operation 1
   → SAVEPOINT A
   → Operation 2
   → ROLLBACK TO A (Partial rollback)
   ```

## 🚀 Installation & Setup

### Prerequisites

- Python 3.7 or higher
- Tkinter (usually included with Python)
- SQLite3 (included with Python)

### Installation Steps

1. **Navigate to project directory**:
   ```powershell
   cd c:\Users\Asjal\Desktop\DB_Project
   ```

2. **No additional packages required** - uses only Python standard library

3. **Initialize database** (automatic on first run):
   ```powershell
   python frontend/banking_gui.py
   ```

## 💻 Usage

### Running the GUI Application

```powershell
python frontend/banking_gui.py
```

### Running Tests

```powershell
python tests/test_suite.py
```

### Application Modules

1. **Customer Management**
   - Register new customers
   - Search existing customers
   - View customer details

2. **Account Management**
   - Create accounts for customers
   - View all accounts
   - Check account balances

3. **Transactions**
   - Deposit: Add money to accounts
   - Withdrawal: Remove money from accounts
   - Transfer: Move money between accounts
   - History: View transaction logs

4. **Reports**
   - System statistics
   - Account summaries
   - Transaction analytics

5. **TCL Demo**
   - Live demonstration of TCL commands
   - Test scenarios with results

## 📊 Testing

The test suite covers:

- ✓ Customer creation and validation
- ✓ Account creation and management
- ✓ Deposit operations with COMMIT
- ✓ Withdrawal with insufficient funds (ROLLBACK)
- ✓ Transfer atomicity
- ✓ Savepoint functionality
- ✓ Transaction history tracking
- ✓ Audit log generation

## 🔒 Security Features

- CNIC uniqueness validation
- Balance integrity checks
- Atomic transaction processing
- Complete audit trail
- Error handling with automatic rollback

## 📈 Future Enhancements

1. **Multi-user Support**: Add user authentication and authorization
2. **Interest Calculation**: Automatic interest on savings accounts
3. **Loan Management**: Track loans and EMI payments
4. **ATM Simulation**: Simulate ATM operations
5. **Mobile Banking**: Web-based interface
6. **Advanced Reporting**: Data visualization and analytics
7. **Backup & Recovery**: Automated database backups
8. **Encryption**: Sensitive data encryption

## 🎓 Educational Value

This project demonstrates:

- Database design principles
- Transaction management concepts
- ACID properties implementation
- GUI development with Python
- Error handling and validation
- Audit logging best practices

## 📝 Documentation

Complete documentation includes:

1. Entity-Relationship Diagram (ERD)
2. Database schema explanation
3. TCL command implementation details
4. Test results and analysis
5. User guide for GUI application

## 🤝 Contributors

Database Management Systems Project - 2025

## 📄 License

This is an educational project for database management systems coursework.

## 🆘 Troubleshooting

### Database Issues

If the database becomes corrupted:
```powershell
Remove-Item database/banking_system.db
python frontend/banking_gui.py  # Will recreate database
```

### Import Errors

Ensure you're running from the project root:
```powershell
cd c:\Users\Asjal\Desktop\DB_Project
python frontend/banking_gui.py
```

## 📞 Support

For issues or questions about the project, please refer to the documentation folder or contact the project team.

---

**Core Banking System** - Demonstrating Transaction Control with TCL
