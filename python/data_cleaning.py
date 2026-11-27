from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
raw=ROOT/"dataset/raw/employee_data.csv"
out=ROOT/"dataset/cleaned/employee_data_cleaned.csv"
report=ROOT/"reports/cleaning_summary.txt"
df=pd.read_csv(raw)
initial=len(df)
text_cols=["Employee_ID","Employee_Name","Gender","Department","Job_Title","Employment_Status","Location"]
for c in text_cols:
    df[c]=df[c].astype("string").str.strip()
df=df.replace({"":pd.NA,"nan":pd.NA,"None":pd.NA})
df["Salary"]=pd.to_numeric(df["Salary"],errors="coerce")
df["Experience_Years"]=pd.to_numeric(df["Experience_Years"],errors="coerce")
df["Hire_Date"]=pd.to_datetime(df["Hire_Date"],errors="coerce")
dup=int(df["Employee_ID"].duplicated().sum())
df=df.drop_duplicates(subset=["Employee_ID"],keep="first")
missing_names=int(df["Employee_Name"].isna().sum())
missing_depts=int(df["Department"].isna().sum())
df=df.dropna(subset=["Employee_ID","Employee_Name","Department"])
bad_salary=int((df["Salary"]<=0).sum())
df.loc[df["Salary"]<=0,"Salary"]=pd.NA
missing_salary=int(df["Salary"].isna().sum())
df=df.dropna(subset=["Salary"])
future=int((df["Hire_Date"]>pd.Timestamp.today().normalize()).sum())
df=df.dropna(subset=["Hire_Date"])
df=df[df["Hire_Date"]<=pd.Timestamp.today().normalize()]
df["Department"]=df["Department"].str.title()
df["Employment_Status"]=df["Employment_Status"].fillna("Unknown").str.title()
df["Salary_Band"]=pd.cut(df["Salary"],[0,500000,1000000,1500000,float("inf")],labels=["Low","Medium","High","Premium"]).astype("string")
df["Hire_Date"]=df["Hire_Date"].dt.strftime("%Y-%m-%d")
df["Salary"]=df["Salary"].round().astype("int64")
df["Experience_Years"]=df["Experience_Years"].fillna(0).astype("int64")
df=df.sort_values("Employee_ID").reset_index(drop=True)
out.parent.mkdir(parents=True,exist_ok=True); report.parent.mkdir(parents=True,exist_ok=True)
df.to_csv(out,index=False)
summary=("CLEANING SUMMARY\n"
 f"Initial rows: {initial}\nDuplicate employee IDs removed: {dup}\n"
 f"Missing names detected: {missing_names}\nMissing departments detected: {missing_depts}\n"
 f"Invalid salaries (<=0): {bad_salary}\nMissing/invalid salary records removed: {missing_salary}\n"
 f"Future hire dates removed: {future}\nFinal cleaned rows: {len(df)}\nCleaned CSV: {out}\n")
report.write_text(summary,encoding="utf-8")
print(summary)
