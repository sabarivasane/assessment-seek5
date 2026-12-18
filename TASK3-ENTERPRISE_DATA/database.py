import sqlite3

DB_NAME = "enterprise.db"


def create_database():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            emp_id INTEGER PRIMARY KEY,
            emp_name TEXT,
            department TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leave_balance (
            emp_id INTEGER PRIMARY KEY,
            leave_balance INTEGER,
            FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
        )
    """)

    cursor.executemany("""
        INSERT OR IGNORE INTO employees
        (emp_id, emp_name, department)
        VALUES (?, ?, ?)
    """, [
        (101, "Arun", "HR"),
        (102, "Priya", "Finance"),
        (103, "Kumar", "IT"),
        (104, "Divya", "HR")
    ])

    cursor.executemany("""
        INSERT OR IGNORE INTO leave_balance
        (emp_id, leave_balance)
        VALUES (?, ?)
    """, [
        (101, 12),
        (102, 10),
        (103, 15),
        (104, 8)
    ])

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_database()
    print("Database created successfully!")