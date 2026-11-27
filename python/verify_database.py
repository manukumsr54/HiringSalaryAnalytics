import sqlite3
from pathlib import Path

root = Path(__file__).resolve().parents[1]
db_path = root / "database" / "hr_analytics.db"

conn = sqlite3.connect(db_path)

tables = conn.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
""").fetchall()

print("Tables:", tables)

count = conn.execute("""
    SELECT COUNT(*)
    FROM employees
""").fetchone()[0]

print("Employee count:", count)

rows = conn.execute("""
    SELECT employee_id, employee_name, department, salary
    FROM employees
    LIMIT 5
""").fetchall()

print("\nFirst 5 employees:")

for row in rows:
    print(row)

conn.close()