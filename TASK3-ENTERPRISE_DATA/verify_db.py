import sqlite3

conn = sqlite3.connect("enterprise.db")

cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")

print(cursor.fetchall())
cursor = conn.cursor()
cursor.execute("SELECT * FROM employees")
print(cursor.fetchall())
cursor.execute("SELECT * FROM leave_balance")
print(cursor.fetchall())
conn.close()

