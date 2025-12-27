"""
Test script to verify CNIC and Contact validation
"""
import sys
sys.path.insert(0, '.')

from database.db_manager import DatabaseManager, CustomerManager

def test_validation():
    print("\n" + "="*60)
    print("TESTING CNIC AND CONTACT VALIDATION")
    print("="*60)
    
    db = DatabaseManager("database/banking_system.db")
    customer_mgr = CustomerManager(db)
    
    # Test 1: Valid customer (should succeed)
    print("\n[Test 1] Valid customer (15-digit CNIC, 11-digit Contact)")
    success, msg = customer_mgr.create_customer(
        "Test User", 
        "123456789012345",  # 15 digits
        "03001234567",       # 11 digits
        "Test Address",
        "test@email.com"
    )
    print(f"Result: {'✓ PASS' if success else '✗ FAIL'}")
    print(f"Message: {msg}")
    
    # Test 2: CNIC with letters (should fail)
    print("\n[Test 2] CNIC with letters (should fail)")
    success, msg = customer_mgr.create_customer(
        "Test User 2", 
        "12345ABC9012345",  # Contains letters
        "03001234568",
        "Test Address"
    )
    print(f"Result: {'✓ PASS' if not success else '✗ FAIL'}")
    print(f"Message: {msg}")
    
    # Test 3: CNIC too short (should fail)
    print("\n[Test 3] CNIC too short - 10 digits (should fail)")
    success, msg = customer_mgr.create_customer(
        "Test User 3", 
        "1234567890",  # Only 10 digits
        "03001234569",
        "Test Address"
    )
    print(f"Result: {'✓ PASS' if not success else '✗ FAIL'}")
    print(f"Message: {msg}")
    
    # Test 4: CNIC too long (should fail)
    print("\n[Test 4] CNIC too long - 20 digits (should fail)")
    success, msg = customer_mgr.create_customer(
        "Test User 4", 
        "12345678901234567890",  # 20 digits
        "03001234560",
        "Test Address"
    )
    print(f"Result: {'✓ PASS' if not success else '✗ FAIL'}")
    print(f"Message: {msg}")
    
    # Test 5: Contact with letters (should fail)
    print("\n[Test 5] Contact with letters (should fail)")
    success, msg = customer_mgr.create_customer(
        "Test User 5", 
        "123456789012346",
        "0300ABC4567",  # Contains letters
        "Test Address"
    )
    print(f"Result: {'✓ PASS' if not success else '✗ FAIL'}")
    print(f"Message: {msg}")
    
    # Test 6: Contact too short (should fail)
    print("\n[Test 6] Contact too short - 8 digits (should fail)")
    success, msg = customer_mgr.create_customer(
        "Test User 6", 
        "123456789012347",
        "03001234",  # Only 8 digits
        "Test Address"
    )
    print(f"Result: {'✓ PASS' if not success else '✗ FAIL'}")
    print(f"Message: {msg}")
    
    # Test 7: Contact too long (should fail)
    print("\n[Test 7] Contact too long - 15 digits (should fail)")
    success, msg = customer_mgr.create_customer(
        "Test User 7", 
        "123456789012348",
        "030012345671234",  # 15 digits
        "Test Address"
    )
    print(f"Result: {'✓ PASS' if not success else '✗ FAIL'}")
    print(f"Message: {msg}")
    
    # Test 8: Special characters in CNIC (should fail)
    print("\n[Test 8] CNIC with special characters (should fail)")
    success, msg = customer_mgr.create_customer(
        "Test User 8", 
        "12345-67890-123",  # Contains dashes
        "03001234571",
        "Test Address"
    )
    print(f"Result: {'✓ PASS' if not success else '✗ FAIL'}")
    print(f"Message: {msg}")
    
    # Test 9: Special characters in Contact (should fail)
    print("\n[Test 9] Contact with special characters (should fail)")
    success, msg = customer_mgr.create_customer(
        "Test User 9", 
        "123456789012349",
        "0300-123456",  # Contains dash
        "Test Address"
    )
    print(f"Result: {'✓ PASS' if not success else '✗ FAIL'}")
    print(f"Message: {msg}")
    
    print("\n" + "="*60)
    print("VALIDATION TESTING COMPLETE")
    print("="*60 + "\n")

if __name__ == "__main__":
    test_validation()
