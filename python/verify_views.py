import sqlite3
from pathlib import Path

root = Path(__file__).resolve().parents[1]

db_path = root / "database" / "hr_analytics.db"

conn = sqlite3.connect(db_path)

# Get all views
cursor = conn.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'view'
""")

views = cursor.fetchall()

print("Created Views:")
for view in views:
    print(view[0])

print("\nDepartment Salary Summary:")

cursor = conn.execute("""
    SELECT *
    FROM department_salary_summary
    ORDER BY average_salary DESC
""")

for row in cursor.fetchall():
    print(row)

conn.close()