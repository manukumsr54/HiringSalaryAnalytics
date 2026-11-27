
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parents[1]

file_path = root / "dataset" / "cleaned" / "employee_data_cleaned.csv"

df = pd.read_csv(file_path)

print("\n===== BUSINESS INSIGHTS =====")

# 1. Employee count by department
print("\n1. Employee Count by Department")
print(df["Department"].value_counts())

# 2. Average salary by department
print("\n2. Average Salary by Department")
print(
    df.groupby("Department")["Salary"]
    .mean()
    .sort_values(ascending=False)
    .round(2)
)

# 3. Highest paying department
print("\n3. Highest Paying Department")
print(df.groupby("Department")["Salary"].mean().idxmax())

# 4. Lowest paying department
print("\n4. Lowest Paying Department")
print(df.groupby("Department")["Salary"].mean().idxmin())

# 5. Employment status distribution
print("\n5. Employment Status Distribution")
print(df["Employment_Status"].value_counts())

# 6. Hiring trend by year
print("\n6. Hiring Trend by Year")
df["Hire_Date"] = pd.to_datetime(df["Hire_Date"])

print(
    df["Hire_Date"]
    .dt.year
    .value_counts()
    .sort_index()
)

# 7. Average experience by department
print("\n7. Average Experience by Department")
print(
    df.groupby("Department")["Experience_Years"]
    .mean()
    .sort_values(ascending=False)
    .round(2)
)

# 8. Salary range by department
print("\n8. Salary Range by Department")

salary_summary = df.groupby("Department")["Salary"].agg(
    Minimum_Salary="min",
    Maximum_Salary="max"
)

print(salary_summary)

print("\n===== ANALYSIS COMPLETED =====")
