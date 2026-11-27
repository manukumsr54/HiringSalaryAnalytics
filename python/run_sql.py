
import sqlite3
from pathlib import Path

root = Path(__file__).resolve().parents[1]

db_path = root / "database" / "hr_analytics.db"
sql_file = root / "sql" / "04_create_views.sql"

conn = sqlite3.connect(db_path)

sql_text = sql_file.read_text(encoding="utf-8")

queries = [
    query.strip()
    for query in sql_text.split(";")
    if query.strip()
]

for i, query in enumerate(queries, start=1):

    print("\n" + "=" * 60)
    print(f"QUERY {i}")
    print("=" * 60)

    cursor = conn.execute(query)

    # Check whether the query returns results
    if cursor.description is None:
        print("Query executed successfully.")
        continue

    # Display column names
    columns = [description[0] for description in cursor.description]

    print(" | ".join(columns))
    print("-" * 60)

    # Display results
    rows = cursor.fetchall()

    for row in rows:
        print(" | ".join(str(value) for value in row))

conn.commit()
conn.close()

print("\nAll SQL queries executed successfully!")
