"""
Core Banking System - Database Manager
Handles all database operations with TCL (Transaction Control Language) implementation
"""

import sqlite3
from datetime import datetime
from typing import Optional, Tuple, List, Dict
import os


class DatabaseManager:
    """Manages database connections and operations"""
    
    def __init__(self, db_path: str = "database/banking_system.db"):
        """Initialize database manager"""
        self.db_path = db_path
        self.ensure_database_exists()
    
    def ensure_database_exists(self):
        """Create database and tables if they don't exist"""
        os.makedirs(os.path.dirname(self.db_path) if os.path.dirname(self.db_path) else ".", exist_ok=True)
        
        # Create tables if database doesn't exist
        if not os.path.exists(self.db_path):
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Read and execute schema
            schema_path = "database/schema.sql"
            if os.path.exists(schema_path):
                with open(schema_path, 'r') as f:
                    schema_sql = f.read()
                    # Execute each statement separately
                    for statement in schema_sql.split(';'):
                        if statement.strip():
                            try:
                                cursor.execute(statement)
                            except Exception as e:
                                print(f"Warning executing schema: {e}")
                
                conn.commit()
            conn.close()
    
    def get_connection(self) -> sqlite3.Connection:
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        return conn
    
    def log_audit(self, conn: sqlite3.Connection, operation: str, table: str, 
                  record_id: Optional[int], user_action: str, status: str = 'Success'):
        """Log operation to audit table"""
        try:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO AuditLog (Operation, TableAffected, RecordID, UserAction, Status)
                VALUES (?, ?, ?, ?, ?)
            """, (operation, table, record_id, user_action, status))
        except Exception as e:
            print(f"Audit log error: {e}")


class TransactionManager:
    """Handles banking transactions with TCL implementation"""
    
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager
    
    def deposit(self, account_no: int, amount: float, description: str = "") -> Tuple[bool, str]:
        """
        Deposit money into account
        Demonstrates: BEGIN TRANSACTION -> UPDATE -> COMMIT
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            # BEGIN TRANSACTION (implicit in Python DB-API)
            cursor.execute("BEGIN TRANSACTION")
            
            # Check if account exists and is active
            cursor.execute("""
                SELECT AccountNo, Balance, Status FROM Account 
                WHERE AccountNo = ?
            """, (account_no,))
            account = cursor.fetchone()
            
            if not account:
                raise Exception(f"Account {account_no} not found")
            
            if account['Status'] != 'Active':
                raise Exception(f"Account {account_no} is not active")
            
            if amount <= 0:
                raise Exception("Deposit amount must be positive")
            
            # Update account balance
            new_balance = account['Balance'] + amount
            cursor.execute("""
                UPDATE Account 
                SET Balance = ?, LastTransaction = CURRENT_TIMESTAMP
                WHERE AccountNo = ?
            """, (new_balance, account_no))
            
            # Insert transaction record
            cursor.execute("""
                INSERT INTO [Transaction] (ToAccount, Amount, TransactionType, Description, Status)
                VALUES (?, ?, 'Deposit', ?, 'Completed')
            """, (account_no, amount, description or f"Deposit to account {account_no}"))
            
            trans_id = cursor.lastrowid
            
            # Log to audit
            self.db.log_audit(conn, 'DEPOSIT', 'Account', account_no, 
                            f"Deposited {amount} to account {account_no}", 'Success')
            
            # COMMIT - Make changes permanent
            conn.commit()
            
            return True, f"Deposit successful! Transaction ID: {trans_id}. New balance: {new_balance:.2f}"
        
        except Exception as e:
            # ROLLBACK - Undo all changes
            conn.rollback()
            self.db.log_audit(conn, 'DEPOSIT', 'Account', account_no, 
                            f"Failed deposit: {str(e)}", 'Rollback')
            conn.commit()  # Commit the audit log
            return False, f"Deposit failed: {str(e)}"
        
        finally:
            conn.close()
    
    def withdrawal(self, account_no: int, amount: float, description: str = "") -> Tuple[bool, str]:
        """
        Withdraw money from account
        Demonstrates: BEGIN TRANSACTION -> UPDATE -> COMMIT/ROLLBACK on error
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            # BEGIN TRANSACTION
            cursor.execute("BEGIN TRANSACTION")
            
            # Check account
            cursor.execute("""
                SELECT AccountNo, Balance, Status FROM Account 
                WHERE AccountNo = ?
            """, (account_no,))
            account = cursor.fetchone()
            
            if not account:
                raise Exception(f"Account {account_no} not found")
            
            if account['Status'] != 'Active':
                raise Exception(f"Account {account_no} is not active")
            
            if amount <= 0:
                raise Exception("Withdrawal amount must be positive")
            
            # Check sufficient balance
            if account['Balance'] < amount:
                raise Exception(f"Insufficient balance. Available: {account['Balance']:.2f}")
            
            # Update account balance
            new_balance = account['Balance'] - amount
            cursor.execute("""
                UPDATE Account 
                SET Balance = ?, LastTransaction = CURRENT_TIMESTAMP
                WHERE AccountNo = ?
            """, (new_balance, account_no))
            
            # Insert transaction record
            cursor.execute("""
                INSERT INTO [Transaction] (FromAccount, Amount, TransactionType, Description, Status)
                VALUES (?, ?, 'Withdrawal', ?, 'Completed')
            """, (account_no, amount, description or f"Withdrawal from account {account_no}"))
            
            trans_id = cursor.lastrowid
            
            # Log to audit
            self.db.log_audit(conn, 'WITHDRAWAL', 'Account', account_no, 
                            f"Withdrew {amount} from account {account_no}", 'Success')
            
            # COMMIT
            conn.commit()
            
            return True, f"Withdrawal successful! Transaction ID: {trans_id}. New balance: {new_balance:.2f}"
        
        except Exception as e:
            # ROLLBACK on error
            conn.rollback()
            self.db.log_audit(conn, 'WITHDRAWAL', 'Account', account_no, 
                            f"Failed withdrawal: {str(e)}", 'Rollback')
            conn.commit()
            return False, f"Withdrawal failed: {str(e)}"
        
        finally:
            conn.close()
    
    def transfer(self, from_account: int, to_account: int, amount: float, 
                 description: str = "") -> Tuple[bool, str]:
        """
        Transfer money between accounts
        Demonstrates: BEGIN -> Debit Sender -> Credit Receiver -> COMMIT (Atomic operation)
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            # BEGIN TRANSACTION
            cursor.execute("BEGIN TRANSACTION")
            
            # Validate both accounts
            cursor.execute("""
                SELECT AccountNo, Balance, Status FROM Account 
                WHERE AccountNo IN (?, ?)
            """, (from_account, to_account))
            accounts = {row['AccountNo']: row for row in cursor.fetchall()}
            
            if from_account not in accounts:
                raise Exception(f"Source account {from_account} not found")
            if to_account not in accounts:
                raise Exception(f"Destination account {to_account} not found")
            
            from_acc = accounts[from_account]
            to_acc = accounts[to_account]
            
            if from_acc['Status'] != 'Active':
                raise Exception(f"Source account {from_account} is not active")
            if to_acc['Status'] != 'Active':
                raise Exception(f"Destination account {to_account} is not active")
            
            if amount <= 0:
                raise Exception("Transfer amount must be positive")
            
            # Check sufficient balance
            if from_acc['Balance'] < amount:
                raise Exception(f"Insufficient balance. Available: {from_acc['Balance']:.2f}")
            
            # DEBIT from sender
            new_from_balance = from_acc['Balance'] - amount
            cursor.execute("""
                UPDATE Account 
                SET Balance = ?, LastTransaction = CURRENT_TIMESTAMP
                WHERE AccountNo = ?
            """, (new_from_balance, from_account))
            
            # CREDIT to receiver
            new_to_balance = to_acc['Balance'] + amount
            cursor.execute("""
                UPDATE Account 
                SET Balance = ?, LastTransaction = CURRENT_TIMESTAMP
                WHERE AccountNo = ?
            """, (new_to_balance, to_account))
            
            # Insert transaction record
            cursor.execute("""
                INSERT INTO [Transaction] (FromAccount, ToAccount, Amount, TransactionType, Description, Status)
                VALUES (?, ?, ?, 'Transfer', ?, 'Completed')
            """, (from_account, to_account, amount, 
                  description or f"Transfer from {from_account} to {to_account}"))
            
            trans_id = cursor.lastrowid
            
            # Log to audit
            self.db.log_audit(conn, 'TRANSFER', 'Account', from_account, 
                            f"Transferred {amount} from {from_account} to {to_account}", 'Success')
            
            # COMMIT - Both accounts updated atomically
            conn.commit()
            
            return True, (f"Transfer successful! Transaction ID: {trans_id}\n"
                         f"From account {from_account} new balance: {new_from_balance:.2f}\n"
                         f"To account {to_account} new balance: {new_to_balance:.2f}")
        
        except Exception as e:
            # ROLLBACK - Both accounts remain unchanged
            conn.rollback()
            self.db.log_audit(conn, 'TRANSFER', 'Account', from_account, 
                            f"Failed transfer: {str(e)}", 'Rollback')
            conn.commit()
            return False, f"Transfer failed: {str(e)}"
        
        finally:
            conn.close()
    
    def transfer_with_savepoint(self, from_account: int, to_account: int, amount: float,
                                description: str = "") -> Tuple[bool, str]:
        """
        Transfer with SAVEPOINT demonstration
        Shows partial rollback capability
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            # BEGIN TRANSACTION
            cursor.execute("BEGIN TRANSACTION")
            
            # Create initial audit entry
            cursor.execute("""
                INSERT INTO AuditLog (Operation, TableAffected, UserAction, Status)
                VALUES ('TRANSFER_START', 'Transaction', 'Transfer initiated', 'Success')
            """)
            
            # SAVEPOINT A - Mark this point
            cursor.execute("SAVEPOINT savepoint_a")
            
            # Perform transfer operations
            cursor.execute("""
                SELECT AccountNo, Balance, Status FROM Account 
                WHERE AccountNo IN (?, ?)
            """, (from_account, to_account))
            accounts = {row['AccountNo']: row for row in cursor.fetchall()}
            
            if from_account not in accounts or to_account not in accounts:
                # ROLLBACK TO SAVEPOINT A
                cursor.execute("ROLLBACK TO SAVEPOINT savepoint_a")
                raise Exception("One or both accounts not found")
            
            from_acc = accounts[from_account]
            to_acc = accounts[to_account]
            
            if from_acc['Balance'] < amount:
                # ROLLBACK TO SAVEPOINT A - Undo operations after savepoint
                cursor.execute("ROLLBACK TO SAVEPOINT savepoint_a")
                raise Exception(f"Insufficient balance")
            
            # Update balances
            cursor.execute("""
                UPDATE Account 
                SET Balance = Balance - ?, LastTransaction = CURRENT_TIMESTAMP
                WHERE AccountNo = ?
            """, (amount, from_account))
            
            cursor.execute("""
                UPDATE Account 
                SET Balance = Balance + ?, LastTransaction = CURRENT_TIMESTAMP
                WHERE AccountNo = ?
            """, (amount, to_account))
            
            # Insert transaction
            cursor.execute("""
                INSERT INTO [Transaction] (FromAccount, ToAccount, Amount, TransactionType, Description, Status)
                VALUES (?, ?, ?, 'Transfer', ?, 'Completed')
            """, (from_account, to_account, amount, description))
            
            trans_id = cursor.lastrowid
            
            # RELEASE SAVEPOINT (optional, commits savepoint)
            cursor.execute("RELEASE SAVEPOINT savepoint_a")
            
            # Final COMMIT
            conn.commit()
            
            return True, f"Transfer with savepoint successful! Transaction ID: {trans_id}"
        
        except Exception as e:
            conn.rollback()
            return False, f"Transfer failed: {str(e)}"
        
        finally:
            conn.close()
    
    def get_account_balance(self, account_no: int) -> Optional[float]:
        """Get current account balance"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("SELECT Balance FROM Account WHERE AccountNo = ?", (account_no,))
            result = cursor.fetchone()
            return result['Balance'] if result else None
        finally:
            conn.close()
    
    def get_transaction_history(self, account_no: int, limit: int = 50) -> List[Dict]:
        """Get transaction history for an account"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                SELECT TransID, FromAccount, ToAccount, Amount, TransactionType, 
                       DateTime, Description, Status
                FROM [Transaction]
                WHERE FromAccount = ? OR ToAccount = ?
                ORDER BY DateTime DESC
                LIMIT ?
            """, (account_no, account_no, limit))
            
            return [dict(row) for row in cursor.fetchall()]
        finally:
            conn.close()


class CustomerManager:
    """Manages customer operations"""
    
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager
    
    def create_customer(self, name: str, cnic: str, contact: str, 
                       address: str = "", email: str = "") -> Tuple[bool, str]:
        """Create new customer"""
        
        # Validate CNIC: must be exactly 13 digits
        if not cnic.isdigit():
            return False, "CNIC must contain only numeric digits (0-9)"
        if len(cnic) != 13:
            return False, f"CNIC must be exactly 13 digits. You entered {len(cnic)} digits"
        
        # Validate Contact: must be exactly 11 digits
        if not contact.isdigit():
            return False, "Phone number must contain only numeric digits (0-9)"
        if len(contact) != 11:
            return False, f"Phone number must be exactly 11 digits. You entered {len(contact)} digits"
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("BEGIN TRANSACTION")
            
            cursor.execute("""
                INSERT INTO Customer (Name, CNIC, Contact, Address, Email)
                VALUES (?, ?, ?, ?, ?)
            """, (name, cnic, contact, address, email))
            
            customer_id = cursor.lastrowid
            
            self.db.log_audit(conn, 'INSERT', 'Customer', customer_id, 
                            f"Created customer: {name}", 'Success')
            
            conn.commit()
            return True, f"Customer created successfully! Customer ID: {customer_id}"
        
        except sqlite3.IntegrityError as e:
            conn.rollback()
            return False, f"Customer creation failed: CNIC already exists"
        except Exception as e:
            conn.rollback()
            return False, f"Customer creation failed: {str(e)}"
        finally:
            conn.close()
    
    def get_all_customers(self) -> List[Dict]:
        """Get all customers"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                SELECT CustomerID, Name, CNIC, Contact, Address, Email, 
                       DateJoined, Status
                FROM Customer
                ORDER BY CustomerID
            """)
            return [dict(row) for row in cursor.fetchall()]
        finally:
            conn.close()
    
    def search_customers(self, search_term: str) -> List[Dict]:
        """Search customers by name or CNIC"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                SELECT CustomerID, Name, CNIC, Contact, Address, Email, Status
                FROM Customer
                WHERE Name LIKE ? OR CNIC LIKE ?
                ORDER BY Name
            """, (f"%{search_term}%", f"%{search_term}%"))
            return [dict(row) for row in cursor.fetchall()]
        finally:
            conn.close()
    
    def delete_customer(self, customer_id: int) -> Tuple[bool, str]:
        """Delete customer and all associated accounts"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("BEGIN TRANSACTION")
            
            # Check if customer exists
            cursor.execute("SELECT CustomerID, Name FROM Customer WHERE CustomerID = ?", (customer_id,))
            customer = cursor.fetchone()
            
            if not customer:
                raise Exception(f"Customer ID {customer_id} not found")
            
            customer_name = customer['Name']
            
            # Check for existing accounts
            cursor.execute("SELECT COUNT(*) as count FROM Account WHERE CustomerID = ?", (customer_id,))
            account_count = cursor.fetchone()['count']
            
            # Delete customer (CASCADE will delete accounts and transactions)
            cursor.execute("DELETE FROM Customer WHERE CustomerID = ?", (customer_id,))
            
            # Log to audit
            self.db.log_audit(conn, 'DELETE', 'Customer', customer_id, 
                            f"Deleted customer: {customer_name} ({account_count} accounts)", 'Success')
            
            conn.commit()
            return True, f"Customer deleted successfully! {account_count} account(s) also removed."
        
        except Exception as e:
            conn.rollback()
            self.db.log_audit(conn, 'DELETE', 'Customer', customer_id, 
                            f"Failed delete: {str(e)}", 'Rollback')
            conn.commit()
            return False, f"Delete failed: {str(e)}"
        
        finally:
            conn.close()
    
    def export_to_excel(self, filename: str = "customers_export.xlsx") -> Tuple[bool, str]:
        """Export all customer data to Excel file"""
        try:
            import openpyxl
            from openpyxl.styles import Font, PatternFill, Alignment
            
            # Get all customers
            customers = self.get_all_customers()
            
            if not customers:
                return False, "No customer data to export"
            
            # Create workbook and sheet
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Customers"
            
            # Define headers
            headers = ['Customer ID', 'Name', 'CNIC', 'Contact', 'Address', 'Email', 'Date Joined', 'Status']
            ws.append(headers)
            
            # Style headers
            header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
            header_font = Font(bold=True, color="FFFFFF")
            
            for cell in ws[1]:
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal="center", vertical="center")
            
            # Add customer data
            for customer in customers:
                ws.append([
                    customer['CustomerID'],
                    customer['Name'],
                    customer['CNIC'],
                    customer['Contact'],
                    customer['Address'] or '',
                    customer['Email'] or '',
                    customer['DateJoined'],
                    customer['Status']
                ])
            
            # Adjust column widths
            column_widths = [12, 20, 15, 15, 30, 25, 20, 12]
            for i, width in enumerate(column_widths, 1):
                ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width = width
            
            # Save file
            wb.save(filename)
            return True, f"Successfully exported {len(customers)} customers to {filename}"
        
        except ImportError:
            return False, "openpyxl library not installed. Run: pip install openpyxl"
        except Exception as e:
            return False, f"Export failed: {str(e)}"


class AccountManager:
    """Manages account operations"""
    
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager
    
    def create_account(self, customer_id: int, account_type: str, 
                      initial_balance: float = 0.0) -> Tuple[bool, str]:
        """Create new account for customer"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("BEGIN TRANSACTION")
            
            # Verify customer exists
            cursor.execute("SELECT CustomerID FROM Customer WHERE CustomerID = ?", (customer_id,))
            if not cursor.fetchone():
                raise Exception(f"Customer ID {customer_id} not found")
            
            # Create account
            cursor.execute("""
                INSERT INTO Account (CustomerID, AccountType, Balance)
                VALUES (?, ?, ?)
            """, (customer_id, account_type, initial_balance))
            
            account_no = cursor.lastrowid
            
            # Log initial deposit if balance > 0
            if initial_balance > 0:
                cursor.execute("""
                    INSERT INTO [Transaction] (ToAccount, Amount, TransactionType, Description, Status)
                    VALUES (?, ?, 'Deposit', 'Initial deposit', 'Completed')
                """, (account_no, initial_balance))
            
            self.db.log_audit(conn, 'INSERT', 'Account', account_no, 
                            f"Created {account_type} account for customer {customer_id}", 'Success')
            
            conn.commit()
            return True, f"Account created successfully! Account No: {account_no}"
        
        except Exception as e:
            conn.rollback()
            return False, f"Account creation failed: {str(e)}"
        finally:
            conn.close()
    
    def get_customer_accounts(self, customer_id: int) -> List[Dict]:
        """Get all accounts for a customer"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                SELECT AccountNo, AccountType, Balance, Status, DateOpened, LastTransaction
                FROM Account
                WHERE CustomerID = ?
                ORDER BY AccountNo
            """, (customer_id,))
            return [dict(row) for row in cursor.fetchall()]
        finally:
            conn.close()
    
    def get_all_accounts(self) -> List[Dict]:
        """Get all accounts with customer info"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                SELECT a.AccountNo, a.CustomerID, c.Name AS CustomerName, 
                       a.AccountType, a.Balance, a.Status, a.DateOpened
                FROM Account a
                JOIN Customer c ON a.CustomerID = c.CustomerID
                ORDER BY a.AccountNo
            """)
            return [dict(row) for row in cursor.fetchall()]
        finally:
            conn.close()
    
    def get_account_info(self, account_no: int) -> Optional[Dict]:
        """Get detailed account information"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                SELECT a.AccountNo, a.CustomerID, c.Name AS CustomerName, c.CNIC,
                       a.AccountType, a.Balance, a.Status, a.DateOpened, a.LastTransaction
                FROM Account a
                JOIN Customer c ON a.CustomerID = c.CustomerID
                WHERE a.AccountNo = ?
            """, (account_no,))
            result = cursor.fetchone()
            return dict(result) if result else None
        finally:
            conn.close()

