
import sqlite3
import pandas as pd
from pathlib import Path

# project folder
root = Path(__file__).resolve().parents[1]

# file paths
csv_file = root / "dataset" / "cleaned" / "employee_data_cleaned.csv"
db_file = root / "database" / "hr_analytics.db"

# create database folder
db_file.parent.mkdir(parents=True, exist_ok=True)

# read cleaned dataset
df = pd.read_csv(csv_file)

# connect to SQLite
conn = sqlite3.connect(db_file)

# remove old table if it exists (rebuild from clean CSV)
conn.execute("DROP TABLE IF EXISTS employees")

# create table
conn.execute("""
CREATE TABLE employees (
    employee_id TEXT PRIMARY KEY,
    employee_name TEXT NOT NULL,
    gender TEXT,
    department TEXT NOT NULL,
    job_title TEXT,
    salary REAL CHECK (salary > 0),
    hire_date TEXT,
    employment_status TEXT,
    experience_years INTEGER,
    location TEXT,
    salary_band TEXT
);
""")

# insert records into existing table
df.to_sql("employees", conn, if_exists="append", index=False)

# indexes for faster filtering
conn.execute("""
CREATE INDEX idx_department
ON employees(department);
""")

conn.execute("""
CREATE INDEX idx_salary
ON employees(salary);
""")

conn.execute("""
CREATE INDEX idx_hire_date
ON employees(hire_date);
""")

# verify record count
count = conn.execute(
    "SELECT COUNT(*) FROM employees"
).fetchone()[0]

print("Database created successfully!")
print("Database path:", db_file)
print("Total employees:", count)

conn.close()
