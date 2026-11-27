from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/"dataset/cleaned/employee_data_cleaned.csv",parse_dates=["Hire_Date"])
out=ROOT/"reports/analysis_summary.txt"
avg=df.Salary.mean()
dept=df.groupby("Department").Salary.agg(["count","mean","min","max"]).sort_values("mean",ascending=False)
monthly=df.groupby(df.Hire_Date.dt.to_period("M").astype(str)).size()
top=df.nlargest(10,"Salary")[["Employee_ID","Employee_Name","Department","Job_Title","Salary"]]
lines=["SALARY & HIRING ANALYSIS",f"Cleaned employee count: {len(df)}",f"Average salary: {avg:,.2f}","",
       "DEPARTMENT SALARY SUMMARY",dept.to_string(),"","MONTHLY HIRES",monthly.to_string(),"","TOP 10 SALARIES",top.to_string()]
out.parent.mkdir(parents=True,exist_ok=True); out.write_text("\n".join(lines),encoding="utf-8")
print("\n".join(lines))
