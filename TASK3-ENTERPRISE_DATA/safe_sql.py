import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().with_name("enterprise.db")


def get_readonly_connection():
    db_uri = f"{DB_PATH.as_uri()}?mode=ro"
    conn = sqlite3.connect(db_uri, uri=True)
    conn.execute("PRAGMA query_only = ON")
    return conn


# Tool 1: Get employee leave balance
def get_leave_balance(emp_id):

    if not isinstance(emp_id, int):
        raise ValueError("Employee ID must be an integer")

    conn = get_readonly_connection()

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT emp_id, leave_balance
            FROM leave_balance
            WHERE emp_id = ?
            """,
            (emp_id,)
        )

        return cursor.fetchall()

    finally:
        conn.close()


# Tool 2: Count employees by department
def count_employees(department):

    if not isinstance(department, str) or not department.strip():
        raise ValueError("Invalid department")

    conn = get_readonly_connection()

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM employees
            WHERE department = ?
            """,
            (department.strip(),)
        )

        return cursor.fetchone()[0]

    finally:
        conn.close()


# Security Testing
if __name__ == "__main__":

    print("Leave Balance:")
    print(get_leave_balance(101))

    print("\nEmployee Count by Department:")
    print(count_employees("HR"))

    print("\nSQL Injection Test:")

    try:
        get_leave_balance("101 OR 1=1")
    except ValueError as e:
        print("Injection Blocked:", e)

    print("\nDROP TABLE Test:")

    conn = get_readonly_connection()

    try:
        conn.execute("DROP TABLE leave_balance")
    except sqlite3.OperationalError as e:
        print("DROP TABLE Blocked:", e)
    finally:
        conn.close()