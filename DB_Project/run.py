"""
Quick Start Script
Initializes database with sample data and launches GUI
"""

import sys
import os
import sqlite3

# Add paths
sys.path.insert(0, os.path.dirname(__file__))


def initialize_database():
    """Initialize database with sample data"""
    print("="*60)
    print("Core Banking System - Database Initialization")
    print("="*60)
    
    db_path = "database/banking_system.db"
    
    # Check if database exists
    if os.path.exists(db_path):
        response = input("\nDatabase already exists. Recreate? (y/n): ")
        if response.lower() != 'y':
            print("Using existing database...")
            return
        os.remove(db_path)
        print("Removed existing database...")
    
    print("\nCreating database schema...")
    
    # Create database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Read and execute schema
    try:
        with open('database/schema.sql', 'r') as f:
            schema_sql = f.read()
            # Execute each statement
            for statement in schema_sql.split(';'):
                if statement.strip():
                    try:
                        cursor.execute(statement)
                    except Exception as e:
                        if 'DROP TABLE' not in statement:  # Ignore drop errors
                            print(f"Warning: {e}")
        
        print("✓ Schema created successfully")
        
        # Load sample data
        print("\nLoading sample data...")
        with open('database/sample_data.sql', 'r') as f:
            sample_sql = f.read()
            for statement in sample_sql.split(';'):
                if statement.strip():
                    cursor.execute(statement)
        
        conn.commit()
        print("✓ Sample data loaded successfully")
        
        # Display summary
        cursor.execute("SELECT COUNT(*) FROM Customer")
        customer_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM Account")
        account_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM [Transaction]")
        transaction_count = cursor.fetchone()[0]
        
        print("\nDatabase Summary:")
        print(f"  Customers: {customer_count}")
        print(f"  Accounts: {account_count}")
        print(f"  Transactions: {transaction_count}")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        conn.rollback()
    finally:
        conn.close()
    
    print("\n" + "="*60)
    print("Database initialization complete!")
    print("="*60)


def main():
    """Main entry point"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║          CORE BANKING SYSTEM - QUICK START                ║")
    print("║        Transaction Control with TCL Implementation         ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print("\n")
    
    # Initialize database
    initialize_database()
    
    # Launch GUI
    print("\nLaunching GUI application...\n")
    
    try:
        from frontend.banking_gui import main as gui_main
        gui_main()
    except Exception as e:
        print(f"\nError launching GUI: {e}")
        import traceback
        traceback.print_exc()
        input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
