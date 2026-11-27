
import sqlite3
import pandas as pd
from pathlib import Path

# Project root folder
root = Path(__file__).resolve().parents[1]

# Database path
db_path = root / "database" / "hr_analytics.db"

# Export folder
export_folder = root / "reports" / "powerbi"
export_folder.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(db_path)

# Tables and views we want to export
datasets = {
    "employees": "employees",
    "department_salary_summary": "department_salary_summary",
    "department_hiring_summary": "department_hiring_summary",
    "yearly_hiring_trend": "yearly_hiring_trend",
    "employee_salary_ranking": "employee_salary_ranking"
}

for name, query in datasets.items():

    df = pd.read_sql_query(f"SELECT * FROM {query}", conn)

    # Save as CSV
    file_path = export_folder / f"{name}.csv"
    df.to_csv(file_path, index=False)

    print(f"Exported: {name}.csv | Rows: {len(df)}")

conn.close()

print("\nAll datasets exported successfully!")
