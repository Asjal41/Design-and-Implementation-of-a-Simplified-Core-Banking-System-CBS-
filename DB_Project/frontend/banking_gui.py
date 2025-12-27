"""
Core Banking System - Tkinter GUI Application
Main application window with all modules
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime
import sys
import os

# Add database directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from database.db_manager import DatabaseManager, CustomerManager, AccountManager, TransactionManager


class BankingSystemGUI:
    """Main GUI Application for Core Banking System"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Core Banking System")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize database managers
        self.db_manager = DatabaseManager("database/banking_system.db")
        self.customer_manager = CustomerManager(self.db_manager)
        self.account_manager = AccountManager(self.db_manager)
        self.transaction_manager = TransactionManager(self.db_manager)
        
        # Setup UI
        self.setup_ui()
        
    def setup_ui(self):
        """Setup main user interface"""
        # Title
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(title_frame, text="Core Banking System", 
                              font=('Arial', 24, 'bold'), bg='#2c3e50', fg='white')
        title_label.pack(pady=20)
        
        subtitle_label = tk.Label(title_frame, text="Transaction Control with TCL Implementation", 
                                 font=('Arial', 10), bg='#2c3e50', fg='#ecf0f1')
        subtitle_label.pack()
        
        # Main container
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create notebook (tabs)
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Create tabs
        self.create_customer_tab()
        self.create_account_tab()
        self.create_transaction_tab()
        self.create_reports_tab()
        self.create_tcl_demo_tab()
        
    def create_customer_tab(self):
        """Create customer management tab"""
        customer_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(customer_frame, text='👤 Customer Management')
        
        # Left panel - Customer form
        left_panel = tk.Frame(customer_frame, bg='white', width=400)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10)
        left_panel.pack_propagate(False)
        
        tk.Label(left_panel, text="Customer Registration", font=('Arial', 14, 'bold'), 
                bg='white').pack(pady=10)
        
        # Form fields
        form_frame = tk.Frame(left_panel, bg='white')
        form_frame.pack(fill=tk.BOTH, expand=True, padx=20)
        
        tk.Label(form_frame, text="Name:", bg='white').grid(row=0, column=0, sticky='w', pady=5)
        self.customer_name = tk.Entry(form_frame, width=30)
        self.customer_name.grid(row=0, column=1, pady=5)
        
        tk.Label(form_frame, text="CNIC:", bg='white').grid(row=1, column=0, sticky='w', pady=5)
        self.customer_cnic = tk.Entry(form_frame, width=30)
        self.customer_cnic.grid(row=1, column=1, pady=5)
        
        tk.Label(form_frame, text="Contact:", bg='white').grid(row=2, column=0, sticky='w', pady=5)
        self.customer_contact = tk.Entry(form_frame, width=30)
        self.customer_contact.grid(row=2, column=1, pady=5)
        
        tk.Label(form_frame, text="Address:", bg='white').grid(row=3, column=0, sticky='w', pady=5)
        self.customer_address = tk.Entry(form_frame, width=30)
        self.customer_address.grid(row=3, column=1, pady=5)
        
        tk.Label(form_frame, text="Email:", bg='white').grid(row=4, column=0, sticky='w', pady=5)
        self.customer_email = tk.Entry(form_frame, width=30)
        self.customer_email.grid(row=4, column=1, pady=5)
        
        # Buttons
        btn_frame = tk.Frame(form_frame, bg='white')
        btn_frame.grid(row=5, column=0, columnspan=2, pady=20)
        
        tk.Button(btn_frame, text="Register Customer", bg='#27ae60', fg='white',
                 font=('Arial', 10, 'bold'), command=self.register_customer,
                 width=15).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Clear Form", bg='#95a5a6', fg='white',
                 font=('Arial', 10, 'bold'), command=self.clear_customer_form,
                 width=15).pack(side=tk.LEFT, padx=5)
        
        # Right panel - Customer list
        right_panel = tk.Frame(customer_frame, bg='white')
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tk.Label(right_panel, text="Registered Customers", font=('Arial', 14, 'bold'), 
                bg='white').pack(pady=10)
        
        # Search
        search_frame = tk.Frame(right_panel, bg='white')
        search_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(search_frame, text="Search:", bg='white').pack(side=tk.LEFT, padx=5)
        self.customer_search = tk.Entry(search_frame, width=30)
        self.customer_search.pack(side=tk.LEFT, padx=5)
        tk.Button(search_frame, text="Search", command=self.search_customers,
                 bg='#3498db', fg='white').pack(side=tk.LEFT, padx=5)
        tk.Button(search_frame, text="Refresh", command=self.refresh_customers,
                 bg='#9b59b6', fg='white').pack(side=tk.LEFT, padx=5)
        tk.Button(search_frame, text="Delete Selected", command=self.delete_customer,
                 bg='#e74c3c', fg='white').pack(side=tk.LEFT, padx=5)
        tk.Button(search_frame, text="Export to Excel", command=self.export_customers_to_excel,
                 bg='#27ae60', fg='white').pack(side=tk.LEFT, padx=5)
        
        # Customer tree
        tree_frame = tk.Frame(right_panel, bg='white')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview
        self.customer_tree = ttk.Treeview(tree_frame, yscrollcommand=scrollbar.set,
                                         columns=('ID', 'Name', 'CNIC', 'Contact', 'Status'),
                                         show='headings', height=20)
        
        self.customer_tree.heading('ID', text='ID')
        self.customer_tree.heading('Name', text='Name')
        self.customer_tree.heading('CNIC', text='CNIC')
        self.customer_tree.heading('Contact', text='Contact')
        self.customer_tree.heading('Status', text='Status')
        
        self.customer_tree.column('ID', width=50)
        self.customer_tree.column('Name', width=150)
        self.customer_tree.column('CNIC', width=120)
        self.customer_tree.column('Contact', width=120)
        self.customer_tree.column('Status', width=80)
        
        self.customer_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.customer_tree.yview)
        
        # Load customers
        self.refresh_customers()
    
    def create_account_tab(self):
        """Create account management tab"""
        account_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(account_frame, text='💳 Account Management')
        
        # Left panel - Account form
        left_panel = tk.Frame(account_frame, bg='white', width=400)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10)
        left_panel.pack_propagate(False)
        
        tk.Label(left_panel, text="Create New Account", font=('Arial', 14, 'bold'), 
                bg='white').pack(pady=10)
        
        form_frame = tk.Frame(left_panel, bg='white')
        form_frame.pack(fill=tk.BOTH, expand=True, padx=20)
        
        tk.Label(form_frame, text="Customer ID:", bg='white').grid(row=0, column=0, sticky='w', pady=5)
        self.account_customer_id = tk.Entry(form_frame, width=30)
        self.account_customer_id.grid(row=0, column=1, pady=5)
        
        tk.Label(form_frame, text="Account Type:", bg='white').grid(row=1, column=0, sticky='w', pady=5)
        self.account_type = ttk.Combobox(form_frame, width=28, 
                                        values=['Savings', 'Current', 'Fixed'], state='readonly')
        self.account_type.grid(row=1, column=1, pady=5)
        self.account_type.current(0)
        
        tk.Label(form_frame, text="Initial Balance:", bg='white').grid(row=2, column=0, sticky='w', pady=5)
        self.account_balance = tk.Entry(form_frame, width=30)
        self.account_balance.insert(0, "0.00")
        self.account_balance.grid(row=2, column=1, pady=5)
        
        btn_frame = tk.Frame(form_frame, bg='white')
        btn_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        tk.Button(btn_frame, text="Create Account", bg='#27ae60', fg='white',
                 font=('Arial', 10, 'bold'), command=self.create_account,
                 width=15).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Clear Form", bg='#95a5a6', fg='white',
                 font=('Arial', 10, 'bold'), command=self.clear_account_form,
                 width=15).pack(side=tk.LEFT, padx=5)
        
        # Right panel - Account list
        right_panel = tk.Frame(account_frame, bg='white')
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tk.Label(right_panel, text="All Accounts", font=('Arial', 14, 'bold'), 
                bg='white').pack(pady=10)
        
        tk.Button(right_panel, text="Refresh Accounts", command=self.refresh_accounts,
                 bg='#9b59b6', fg='white').pack(pady=5)
        
        # Account tree
        tree_frame = tk.Frame(right_panel, bg='white')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.account_tree = ttk.Treeview(tree_frame, yscrollcommand=scrollbar.set,
                                        columns=('AccNo', 'CustID', 'Name', 'Type', 'Balance', 'Status'),
                                        show='headings', height=20)
        
        self.account_tree.heading('AccNo', text='Account No')
        self.account_tree.heading('CustID', text='Customer ID')
        self.account_tree.heading('Name', text='Customer Name')
        self.account_tree.heading('Type', text='Type')
        self.account_tree.heading('Balance', text='Balance')
        self.account_tree.heading('Status', text='Status')
        
        self.account_tree.column('AccNo', width=80)
        self.account_tree.column('CustID', width=80)
        self.account_tree.column('Name', width=150)
        self.account_tree.column('Type', width=80)
        self.account_tree.column('Balance', width=100)
        self.account_tree.column('Status', width=80)
        
        self.account_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.account_tree.yview)
        
        self.refresh_accounts()
    
    def create_transaction_tab(self):
        """Create transaction management tab"""
        transaction_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(transaction_frame, text='💰 Transactions')
        
        # Create sub-tabs for different transaction types
        trans_notebook = ttk.Notebook(transaction_frame)
        trans_notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Deposit tab
        self.create_deposit_tab(trans_notebook)
        
        # Withdrawal tab
        self.create_withdrawal_tab(trans_notebook)
        
        # Transfer tab
        self.create_transfer_tab(trans_notebook)
        
        # Transaction history tab
        self.create_transaction_history_tab(trans_notebook)
    
    def create_deposit_tab(self, parent):
        """Create deposit transaction tab"""
        deposit_frame = tk.Frame(parent, bg='white')
        parent.add(deposit_frame, text='Deposit')
        
        # Center form
        form_frame = tk.Frame(deposit_frame, bg='white')
        form_frame.place(relx=0.5, rely=0.4, anchor='center')
        
        tk.Label(form_frame, text="💵 Deposit Money", font=('Arial', 16, 'bold'), 
                bg='white', fg='#27ae60').grid(row=0, column=0, columnspan=2, pady=20)
        
        tk.Label(form_frame, text="Account Number:", bg='white', font=('Arial', 11)).grid(
            row=1, column=0, sticky='e', padx=10, pady=10)
        self.deposit_account = tk.Entry(form_frame, width=30, font=('Arial', 11))
        self.deposit_account.grid(row=1, column=1, pady=10)
        
        tk.Label(form_frame, text="Amount:", bg='white', font=('Arial', 11)).grid(
            row=2, column=0, sticky='e', padx=10, pady=10)
        self.deposit_amount = tk.Entry(form_frame, width=30, font=('Arial', 11))
        self.deposit_amount.grid(row=2, column=1, pady=10)
        
        tk.Label(form_frame, text="Description:", bg='white', font=('Arial', 11)).grid(
            row=3, column=0, sticky='e', padx=10, pady=10)
        self.deposit_desc = tk.Entry(form_frame, width=30, font=('Arial', 11))
        self.deposit_desc.grid(row=3, column=1, pady=10)
        
        tk.Button(form_frame, text="Deposit", bg='#27ae60', fg='white',
                 font=('Arial', 12, 'bold'), command=self.process_deposit,
                 width=20, height=2).grid(row=4, column=0, columnspan=2, pady=20)
        
        # Result display
        self.deposit_result = scrolledtext.ScrolledText(deposit_frame, height=8, width=80,
                                                       font=('Courier', 10))
        self.deposit_result.place(relx=0.5, rely=0.8, anchor='center')
    
    def create_withdrawal_tab(self, parent):
        """Create withdrawal transaction tab"""
        withdrawal_frame = tk.Frame(parent, bg='white')
        parent.add(withdrawal_frame, text='Withdrawal')
        
        form_frame = tk.Frame(withdrawal_frame, bg='white')
        form_frame.place(relx=0.5, rely=0.4, anchor='center')
        
        tk.Label(form_frame, text="💸 Withdraw Money", font=('Arial', 16, 'bold'), 
                bg='white', fg='#e74c3c').grid(row=0, column=0, columnspan=2, pady=20)
        
        tk.Label(form_frame, text="Account Number:", bg='white', font=('Arial', 11)).grid(
            row=1, column=0, sticky='e', padx=10, pady=10)
        self.withdraw_account = tk.Entry(form_frame, width=30, font=('Arial', 11))
        self.withdraw_account.grid(row=1, column=1, pady=10)
        
        tk.Label(form_frame, text="Amount:", bg='white', font=('Arial', 11)).grid(
            row=2, column=0, sticky='e', padx=10, pady=10)
        self.withdraw_amount = tk.Entry(form_frame, width=30, font=('Arial', 11))
        self.withdraw_amount.grid(row=2, column=1, pady=10)
        
        tk.Label(form_frame, text="Description:", bg='white', font=('Arial', 11)).grid(
            row=3, column=0, sticky='e', padx=10, pady=10)
        self.withdraw_desc = tk.Entry(form_frame, width=30, font=('Arial', 11))
        self.withdraw_desc.grid(row=3, column=1, pady=10)
        
        tk.Button(form_frame, text="Withdraw", bg='#e74c3c', fg='white',
                 font=('Arial', 12, 'bold'), command=self.process_withdrawal,
                 width=20, height=2).grid(row=4, column=0, columnspan=2, pady=20)
        
        self.withdraw_result = scrolledtext.ScrolledText(withdrawal_frame, height=8, width=80,
                                                        font=('Courier', 10))
        self.withdraw_result.place(relx=0.5, rely=0.8, anchor='center')
    
    def create_transfer_tab(self, parent):
        """Create transfer transaction tab"""
        transfer_frame = tk.Frame(parent, bg='white')
        parent.add(transfer_frame, text='Transfer')
        
        form_frame = tk.Frame(transfer_frame, bg='white')
        form_frame.place(relx=0.5, rely=0.4, anchor='center')
        
        tk.Label(form_frame, text="🔄 Transfer Money", font=('Arial', 16, 'bold'), 
                bg='white', fg='#3498db').grid(row=0, column=0, columnspan=2, pady=20)
        
        tk.Label(form_frame, text="From Account:", bg='white', font=('Arial', 11)).grid(
            row=1, column=0, sticky='e', padx=10, pady=10)
        self.transfer_from = tk.Entry(form_frame, width=30, font=('Arial', 11))
        self.transfer_from.grid(row=1, column=1, pady=10)
        
        tk.Label(form_frame, text="To Account:", bg='white', font=('Arial', 11)).grid(
            row=2, column=0, sticky='e', padx=10, pady=10)
        self.transfer_to = tk.Entry(form_frame, width=30, font=('Arial', 11))
        self.transfer_to.grid(row=2, column=1, pady=10)
        
        tk.Label(form_frame, text="Amount:", bg='white', font=('Arial', 11)).grid(
            row=3, column=0, sticky='e', padx=10, pady=10)
        self.transfer_amount = tk.Entry(form_frame, width=30, font=('Arial', 11))
        self.transfer_amount.grid(row=3, column=1, pady=10)
        
        tk.Label(form_frame, text="Description:", bg='white', font=('Arial', 11)).grid(
            row=4, column=0, sticky='e', padx=10, pady=10)
        self.transfer_desc = tk.Entry(form_frame, width=30, font=('Arial', 11))
        self.transfer_desc.grid(row=4, column=1, pady=10)
        
        btn_frame = tk.Frame(form_frame, bg='white')
        btn_frame.grid(row=5, column=0, columnspan=2, pady=20)
        
        tk.Button(btn_frame, text="Transfer (Standard)", bg='#3498db', fg='white',
                 font=('Arial', 11, 'bold'), command=self.process_transfer,
                 width=18, height=2).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Transfer (Savepoint)", bg='#9b59b6', fg='white',
                 font=('Arial', 11, 'bold'), command=self.process_transfer_savepoint,
                 width=18, height=2).pack(side=tk.LEFT, padx=5)
        
        self.transfer_result = scrolledtext.ScrolledText(transfer_frame, height=8, width=80,
                                                        font=('Courier', 10))
        self.transfer_result.place(relx=0.5, rely=0.8, anchor='center')
    
    def create_transaction_history_tab(self, parent):
        """Create transaction history tab"""
        history_frame = tk.Frame(parent, bg='white')
        parent.add(history_frame, text='History')
        
        tk.Label(history_frame, text="Transaction History", font=('Arial', 14, 'bold'), 
                bg='white').pack(pady=10)
        
        # Search frame
        search_frame = tk.Frame(history_frame, bg='white')
        search_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(search_frame, text="Account Number:", bg='white').pack(side=tk.LEFT, padx=5)
        self.history_account = tk.Entry(search_frame, width=20)
        self.history_account.pack(side=tk.LEFT, padx=5)
        tk.Button(search_frame, text="View History", command=self.view_transaction_history,
                 bg='#3498db', fg='white').pack(side=tk.LEFT, padx=5)
        
        # Tree
        tree_frame = tk.Frame(history_frame, bg='white')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.history_tree = ttk.Treeview(tree_frame, yscrollcommand=scrollbar.set,
                                        columns=('ID', 'From', 'To', 'Amount', 'Type', 'Date', 'Status'),
                                        show='headings', height=20)
        
        for col in ('ID', 'From', 'To', 'Amount', 'Type', 'Date', 'Status'):
            self.history_tree.heading(col, text=col)
            self.history_tree.column(col, width=100)
        
        self.history_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.history_tree.yview)
    
    def create_reports_tab(self):
        """Create reports and analytics tab"""
        reports_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(reports_frame, text='📊 Reports')
        
        tk.Label(reports_frame, text="System Reports & Analytics", 
                font=('Arial', 16, 'bold'), bg='white').pack(pady=20)
        
        # Statistics display
        stats_frame = tk.Frame(reports_frame, bg='white')
        stats_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.stats_text = scrolledtext.ScrolledText(stats_frame, height=25, width=100,
                                                    font=('Courier', 11))
        self.stats_text.pack(fill=tk.BOTH, expand=True)
        
        btn_frame = tk.Frame(reports_frame, bg='white')
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Generate Reports", bg='#16a085', fg='white',
                 font=('Arial', 11, 'bold'), command=self.generate_reports,
                 width=20).pack()
        
        self.generate_reports()
    
    def create_tcl_demo_tab(self):
        """Create TCL demonstration tab"""
        tcl_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(tcl_frame, text='🔧 TCL Demo')
        
        tk.Label(tcl_frame, text="Transaction Control Language (TCL) Demonstration", 
                font=('Arial', 16, 'bold'), bg='white').pack(pady=20)
        
        info_text = """
This tab demonstrates the core TCL commands used in the banking system:

1. COMMIT: Permanently saves all changes made in a transaction
2. ROLLBACK: Undoes all changes made in a transaction if an error occurs
3. SAVEPOINT: Creates a point within a transaction to which you can rollback

All transaction operations (Deposit, Withdrawal, Transfer) in this system use these TCL commands
to ensure data integrity and consistency.

Test Scenarios:
- Deposit: BEGIN → Update Balance → COMMIT (successful operation)
- Withdrawal with Error: BEGIN → Check Balance → ROLLBACK (insufficient funds)
- Transfer: BEGIN → Debit Sender → Credit Receiver → COMMIT (atomic operation)
- Transfer with Savepoint: BEGIN → SAVEPOINT → Operations → ROLLBACK TO SAVEPOINT
        """
        
        info_label = tk.Label(tcl_frame, text=info_text, font=('Arial', 10), 
                             bg='white', justify=tk.LEFT)
        info_label.pack(padx=30, pady=10)
        
        # Demo results
        tk.Label(tcl_frame, text="Test Results:", font=('Arial', 12, 'bold'), 
                bg='white').pack(pady=10)
        
        self.tcl_result = scrolledtext.ScrolledText(tcl_frame, height=15, width=100,
                                                    font=('Courier', 10))
        self.tcl_result.pack(padx=20, pady=10)
        
        tk.Button(tcl_frame, text="Run TCL Tests", bg='#e67e22', fg='white',
                 font=('Arial', 12, 'bold'), command=self.run_tcl_tests,
                 width=20).pack(pady=10)
    
    # Event handlers
    def register_customer(self):
        """Register new customer"""
        name = self.customer_name.get().strip()
        cnic = self.customer_cnic.get().strip()
        contact = self.customer_contact.get().strip()
        address = self.customer_address.get().strip()
        email = self.customer_email.get().strip()
        
        if not all([name, cnic, contact]):
            messagebox.showerror("Error", "Name, CNIC, and Contact are required!")
            return
        
        # Frontend validation for CNIC
        if not cnic.isdigit():
            messagebox.showerror("Invalid CNIC", 
                               "CNIC must contain only numeric digits (0-9).\n"
                               "Please enter numbers only, no letters or special characters.")
            return
        
        if len(cnic) != 13:
            messagebox.showerror("Invalid CNIC Length", 
                               f"CNIC must be exactly 13 digits.\n"
                               f"You entered {len(cnic)} digits.\n"
                               f"Please enter a valid 13-digit CNIC.")
            return
        
        # Frontend validation for Contact
        if not contact.isdigit():
            messagebox.showerror("Invalid Phone Number", 
                               "Phone number must contain only numeric digits (0-9).\n"
                               "Please enter numbers only, no letters or special characters.")
            return
        
        if len(contact) != 11:
            messagebox.showerror("Invalid Phone Number Length", 
                               f"Phone number must be exactly 11 digits.\n"
                               f"You entered {len(contact)} digits.\n"
                               f"Please enter a valid 11-digit phone number.")
            return
        
        success, message = self.customer_manager.create_customer(name, cnic, contact, address, email)
        
        if success:
            messagebox.showinfo("Success", message)
            self.clear_customer_form()
            self.refresh_customers()
        else:
            messagebox.showerror("Error", message)
    
    def clear_customer_form(self):
        """Clear customer form"""
        self.customer_name.delete(0, tk.END)
        self.customer_cnic.delete(0, tk.END)
        self.customer_contact.delete(0, tk.END)
        self.customer_address.delete(0, tk.END)
        self.customer_email.delete(0, tk.END)
    
    def refresh_customers(self):
        """Refresh customer list"""
        for item in self.customer_tree.get_children():
            self.customer_tree.delete(item)
        
        customers = self.customer_manager.get_all_customers()
        for customer in customers:
            self.customer_tree.insert('', 'end', values=(
                customer['CustomerID'],
                customer['Name'],
                customer['CNIC'],
                customer['Contact'],
                customer['Status']
            ))
    
    def search_customers(self):
        """Search customers"""
        search_term = self.customer_search.get().strip()
        if not search_term:
            self.refresh_customers()
            return
        
        for item in self.customer_tree.get_children():
            self.customer_tree.delete(item)
        
        customers = self.customer_manager.search_customers(search_term)
        for customer in customers:
            self.customer_tree.insert('', 'end', values=(
                customer['CustomerID'],
                customer['Name'],
                customer['CNIC'],
                customer['Contact'],
                customer['Status']
            ))
    
    def delete_customer(self):
        """Delete selected customer"""
        selected = self.customer_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a customer to delete!")
            return
        
        # Get customer ID from selected row
        item = self.customer_tree.item(selected[0])
        customer_id = item['values'][0]
        customer_name = item['values'][1]
        
        # Confirm deletion
        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete customer:\n\n"
            f"ID: {customer_id}\n"
            f"Name: {customer_name}\n\n"
            f"This will also delete all associated accounts and transactions!"
        )
        
        if not confirm:
            return
        
        success, message = self.customer_manager.delete_customer(customer_id)
        
        if success:
            messagebox.showinfo("Success", message)
            self.refresh_customers()
        else:
            messagebox.showerror("Error", message)
    
    def export_customers_to_excel(self):
        """Export all customers to Excel file"""
        from tkinter import filedialog
        import os
        
        # Ask user for save location
        filename = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            title="Save Customer Data",
            initialfile="customers_export.xlsx"
        )
        
        if not filename:
            return  # User cancelled
        
        success, message = self.customer_manager.export_to_excel(filename)
        
        if success:
            messagebox.showinfo("Success", f"{message}\n\nFile saved at:\n{os.path.abspath(filename)}")
        else:
            messagebox.showerror("Error", message)
    
    def create_account(self):
        """Create new account"""
        try:
            customer_id = int(self.account_customer_id.get().strip())
            account_type = self.account_type.get()
            initial_balance = float(self.account_balance.get().strip())
            
            success, message = self.account_manager.create_account(
                customer_id, account_type, initial_balance
            )
            
            if success:
                messagebox.showinfo("Success", message)
                self.clear_account_form()
                self.refresh_accounts()
            else:
                messagebox.showerror("Error", message)
        except ValueError:
            messagebox.showerror("Error", "Invalid customer ID or balance!")
    
    def clear_account_form(self):
        """Clear account form"""
        self.account_customer_id.delete(0, tk.END)
        self.account_type.current(0)
        self.account_balance.delete(0, tk.END)
        self.account_balance.insert(0, "0.00")
    
    def refresh_accounts(self):
        """Refresh account list"""
        for item in self.account_tree.get_children():
            self.account_tree.delete(item)
        
        accounts = self.account_manager.get_all_accounts()
        for account in accounts:
            self.account_tree.insert('', 'end', values=(
                account['AccountNo'],
                account['CustomerID'],
                account['CustomerName'],
                account['AccountType'],
                f"{account['Balance']:.2f}",
                account['Status']
            ))
    
    def process_deposit(self):
        """Process deposit transaction"""
        try:
            account_no = int(self.deposit_account.get().strip())
            amount = float(self.deposit_amount.get().strip())
            description = self.deposit_desc.get().strip()
            
            success, message = self.transaction_manager.deposit(account_no, amount, description)
            
            self.deposit_result.delete(1.0, tk.END)
            self.deposit_result.insert(tk.END, f"{'='*60}\n")
            self.deposit_result.insert(tk.END, f"DEPOSIT TRANSACTION\n")
            self.deposit_result.insert(tk.END, f"{'='*60}\n\n")
            self.deposit_result.insert(tk.END, f"Status: {'SUCCESS' if success else 'FAILED'}\n")
            self.deposit_result.insert(tk.END, f"Message: {message}\n")
            
            if success:
                messagebox.showinfo("Success", message)
                self.deposit_account.delete(0, tk.END)
                self.deposit_amount.delete(0, tk.END)
                self.deposit_desc.delete(0, tk.END)
                self.refresh_accounts()
            else:
                messagebox.showerror("Error", message)
        except ValueError:
            messagebox.showerror("Error", "Invalid account number or amount!")
    
    def process_withdrawal(self):
        """Process withdrawal transaction"""
        try:
            account_no = int(self.withdraw_account.get().strip())
            amount = float(self.withdraw_amount.get().strip())
            description = self.withdraw_desc.get().strip()
            
            success, message = self.transaction_manager.withdrawal(account_no, amount, description)
            
            self.withdraw_result.delete(1.0, tk.END)
            self.withdraw_result.insert(tk.END, f"{'='*60}\n")
            self.withdraw_result.insert(tk.END, f"WITHDRAWAL TRANSACTION\n")
            self.withdraw_result.insert(tk.END, f"{'='*60}\n\n")
            self.withdraw_result.insert(tk.END, f"Status: {'SUCCESS' if success else 'FAILED'}\n")
            self.withdraw_result.insert(tk.END, f"Message: {message}\n")
            
            if success:
                messagebox.showinfo("Success", message)
                self.withdraw_account.delete(0, tk.END)
                self.withdraw_amount.delete(0, tk.END)
                self.withdraw_desc.delete(0, tk.END)
                self.refresh_accounts()
            else:
                messagebox.showerror("Error", message)
        except ValueError:
            messagebox.showerror("Error", "Invalid account number or amount!")
    
    def process_transfer(self):
        """Process standard transfer"""
        try:
            from_account = int(self.transfer_from.get().strip())
            to_account = int(self.transfer_to.get().strip())
            amount = float(self.transfer_amount.get().strip())
            description = self.transfer_desc.get().strip()
            
            success, message = self.transaction_manager.transfer(
                from_account, to_account, amount, description
            )
            
            self.transfer_result.delete(1.0, tk.END)
            self.transfer_result.insert(tk.END, f"{'='*60}\n")
            self.transfer_result.insert(tk.END, f"TRANSFER TRANSACTION (Standard)\n")
            self.transfer_result.insert(tk.END, f"{'='*60}\n\n")
            self.transfer_result.insert(tk.END, f"Status: {'SUCCESS' if success else 'FAILED'}\n")
            self.transfer_result.insert(tk.END, f"Message:\n{message}\n")
            
            if success:
                messagebox.showinfo("Success", "Transfer completed successfully!")
                self.transfer_from.delete(0, tk.END)
                self.transfer_to.delete(0, tk.END)
                self.transfer_amount.delete(0, tk.END)
                self.transfer_desc.delete(0, tk.END)
                self.refresh_accounts()
            else:
                messagebox.showerror("Error", message)
        except ValueError:
            messagebox.showerror("Error", "Invalid account number or amount!")
    
    def process_transfer_savepoint(self):
        """Process transfer with savepoint"""
        try:
            from_account = int(self.transfer_from.get().strip())
            to_account = int(self.transfer_to.get().strip())
            amount = float(self.transfer_amount.get().strip())
            description = self.transfer_desc.get().strip()
            
            success, message = self.transaction_manager.transfer_with_savepoint(
                from_account, to_account, amount, description
            )
            
            self.transfer_result.delete(1.0, tk.END)
            self.transfer_result.insert(tk.END, f"{'='*60}\n")
            self.transfer_result.insert(tk.END, f"TRANSFER TRANSACTION (With Savepoint)\n")
            self.transfer_result.insert(tk.END, f"{'='*60}\n\n")
            self.transfer_result.insert(tk.END, f"Status: {'SUCCESS' if success else 'FAILED'}\n")
            self.transfer_result.insert(tk.END, f"Message:\n{message}\n")
            
            if success:
                messagebox.showinfo("Success", "Transfer with savepoint completed!")
                self.transfer_from.delete(0, tk.END)
                self.transfer_to.delete(0, tk.END)
                self.transfer_amount.delete(0, tk.END)
                self.transfer_desc.delete(0, tk.END)
                self.refresh_accounts()
            else:
                messagebox.showerror("Error", message)
        except ValueError:
            messagebox.showerror("Error", "Invalid account number or amount!")
    
    def view_transaction_history(self):
        """View transaction history"""
        try:
            account_no = int(self.history_account.get().strip())
            
            for item in self.history_tree.get_children():
                self.history_tree.delete(item)
            
            transactions = self.transaction_manager.get_transaction_history(account_no)
            for trans in transactions:
                self.history_tree.insert('', 'end', values=(
                    trans['TransID'],
                    trans['FromAccount'] or 'N/A',
                    trans['ToAccount'] or 'N/A',
                    f"{trans['Amount']:.2f}",
                    trans['TransactionType'],
                    trans['DateTime'],
                    trans['Status']
                ))
        except ValueError:
            messagebox.showerror("Error", "Invalid account number!")
    
    def generate_reports(self):
        """Generate system reports"""
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        self.stats_text.delete(1.0, tk.END)
        
        # Header
        self.stats_text.insert(tk.END, "="*80 + "\n")
        self.stats_text.insert(tk.END, "CORE BANKING SYSTEM - COMPREHENSIVE REPORT\n")
        self.stats_text.insert(tk.END, f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        self.stats_text.insert(tk.END, "="*80 + "\n\n")
        
        # Customer statistics
        cursor.execute("SELECT COUNT(*) as count FROM Customer")
        total_customers = cursor.fetchone()['count']
        
        cursor.execute("SELECT COUNT(*) as count FROM Customer WHERE Status = 'Active'")
        active_customers = cursor.fetchone()['count']
        
        self.stats_text.insert(tk.END, "CUSTOMER STATISTICS\n")
        self.stats_text.insert(tk.END, "-" * 40 + "\n")
        self.stats_text.insert(tk.END, f"Total Customers: {total_customers}\n")
        self.stats_text.insert(tk.END, f"Active Customers: {active_customers}\n\n")
        
        # Account statistics
        cursor.execute("SELECT COUNT(*) as count FROM Account")
        total_accounts = cursor.fetchone()['count']
        
        cursor.execute("SELECT AccountType, COUNT(*) as count FROM Account GROUP BY AccountType")
        accounts_by_type = cursor.fetchall()
        
        cursor.execute("SELECT SUM(Balance) as total FROM Account")
        total_balance = cursor.fetchone()['total'] or 0
        
        self.stats_text.insert(tk.END, "ACCOUNT STATISTICS\n")
        self.stats_text.insert(tk.END, "-" * 40 + "\n")
        self.stats_text.insert(tk.END, f"Total Accounts: {total_accounts}\n")
        for row in accounts_by_type:
            self.stats_text.insert(tk.END, f"  {row['AccountType']}: {row['count']}\n")
        self.stats_text.insert(tk.END, f"Total Balance: Rs. {total_balance:,.2f}\n\n")
        
        # Transaction statistics
        cursor.execute("SELECT COUNT(*) as count FROM [Transaction]")
        total_transactions = cursor.fetchone()['count']
        
        cursor.execute("""
            SELECT TransactionType, COUNT(*) as count, SUM(Amount) as total
            FROM [Transaction]
            GROUP BY TransactionType
        """)
        trans_by_type = cursor.fetchall()
        
        self.stats_text.insert(tk.END, "TRANSACTION STATISTICS\n")
        self.stats_text.insert(tk.END, "-" * 40 + "\n")
        self.stats_text.insert(tk.END, f"Total Transactions: {total_transactions}\n")
        for row in trans_by_type:
            self.stats_text.insert(tk.END, 
                f"  {row['TransactionType']}: {row['count']} transactions, "
                f"Rs. {row['total']:,.2f}\n")
        
        # Audit log summary
        cursor.execute("SELECT COUNT(*) as count FROM AuditLog")
        total_audits = cursor.fetchone()['count']
        
        cursor.execute("SELECT Status, COUNT(*) as count FROM AuditLog GROUP BY Status")
        audits_by_status = cursor.fetchall()
        
        self.stats_text.insert(tk.END, "\nAUDIT LOG SUMMARY\n")
        self.stats_text.insert(tk.END, "-" * 40 + "\n")
        self.stats_text.insert(tk.END, f"Total Audit Entries: {total_audits}\n")
        for row in audits_by_status:
            self.stats_text.insert(tk.END, f"  {row['Status']}: {row['count']}\n")
        
        # Top accounts by balance
        cursor.execute("""
            SELECT a.AccountNo, c.Name, a.AccountType, a.Balance
            FROM Account a
            JOIN Customer c ON a.CustomerID = c.CustomerID
            ORDER BY a.Balance DESC
            LIMIT 5
        """)
        top_accounts = cursor.fetchall()
        
        self.stats_text.insert(tk.END, "\nTOP 5 ACCOUNTS BY BALANCE\n")
        self.stats_text.insert(tk.END, "-" * 40 + "\n")
        for row in top_accounts:
            self.stats_text.insert(tk.END, 
                f"Account {row['AccountNo']}: {row['Name']} ({row['AccountType']}) - "
                f"Rs. {row['Balance']:,.2f}\n")
        
        self.stats_text.insert(tk.END, "\n" + "="*80 + "\n")
        
        conn.close()
    
    def run_tcl_tests(self):
        """Run TCL demonstration tests"""
        self.tcl_result.delete(1.0, tk.END)
        
        self.tcl_result.insert(tk.END, "="*70 + "\n")
        self.tcl_result.insert(tk.END, "TCL (Transaction Control Language) TEST SCENARIOS\n")
        self.tcl_result.insert(tk.END, "="*70 + "\n\n")
        
        # Test 1: Successful deposit (COMMIT)
        self.tcl_result.insert(tk.END, "TEST 1: Deposit with COMMIT\n")
        self.tcl_result.insert(tk.END, "-" * 70 + "\n")
        success, message = self.transaction_manager.deposit(1, 1000, "TCL Test Deposit")
        self.tcl_result.insert(tk.END, f"Result: {'SUCCESS' if success else 'FAILED'}\n")
        self.tcl_result.insert(tk.END, f"Message: {message}\n\n")
        
        # Test 2: Withdrawal with error (ROLLBACK)
        self.tcl_result.insert(tk.END, "TEST 2: Withdrawal with Insufficient Funds (ROLLBACK)\n")
        self.tcl_result.insert(tk.END, "-" * 70 + "\n")
        success, message = self.transaction_manager.withdrawal(1, 99999999, "TCL Test - Should Fail")
        self.tcl_result.insert(tk.END, f"Result: {'SUCCESS' if success else 'FAILED (Expected)'}\n")
        self.tcl_result.insert(tk.END, f"Message: {message}\n\n")
        
        # Test 3: Successful transfer (Atomic COMMIT)
        self.tcl_result.insert(tk.END, "TEST 3: Transfer (Atomic Operation with COMMIT)\n")
        self.tcl_result.insert(tk.END, "-" * 70 + "\n")
        success, message = self.transaction_manager.transfer(1, 2, 500, "TCL Test Transfer")
        self.tcl_result.insert(tk.END, f"Result: {'SUCCESS' if success else 'FAILED'}\n")
        self.tcl_result.insert(tk.END, f"Message: {message}\n\n")
        
        # Test 4: Transfer with savepoint
        self.tcl_result.insert(tk.END, "TEST 4: Transfer with SAVEPOINT\n")
        self.tcl_result.insert(tk.END, "-" * 70 + "\n")
        success, message = self.transaction_manager.transfer_with_savepoint(
            2, 1, 200, "TCL Test - Savepoint"
        )
        self.tcl_result.insert(tk.END, f"Result: {'SUCCESS' if success else 'FAILED'}\n")
        self.tcl_result.insert(tk.END, f"Message: {message}\n\n")
        
        self.tcl_result.insert(tk.END, "="*70 + "\n")
        self.tcl_result.insert(tk.END, "All TCL tests completed!\n")
        self.tcl_result.insert(tk.END, "="*70 + "\n")
        
        # Scroll to top to show all results
        self.tcl_result.see("1.0")
        self.tcl_result.update()
        
        messagebox.showinfo("TCL Tests", "All TCL tests completed! Check the results above.")
        self.refresh_accounts()


def main():
    """Main application entry point"""
    root = tk.Tk()
    app = BankingSystemGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

