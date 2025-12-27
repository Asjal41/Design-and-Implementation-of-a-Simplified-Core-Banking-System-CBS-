import sqlite3

conn = sqlite3.connect('database/banking_system.db')
cursor = conn.cursor()

cursor.execute('SELECT CustomerID, Name, CNIC FROM Customer ORDER BY CustomerID')

print('\nExisting Customers in Database:')
print('=' * 60)
for row in cursor.fetchall():
    print(f'ID: {row[0]:2} | Name: {row[1]:20} | CNIC: {row[2]}')
print('=' * 60)

conn.close()
