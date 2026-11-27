from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/"dataset/raw/employee_data.csv")
rows=[]
for col in df.columns:
    missing=int(df[col].isna().sum()+(df[col].astype(str).str.strip()=="").sum())
    rows.append({"Column":col,"Missing_Count":missing,"Duplicate_Values":int(df[col].duplicated().sum()),"Data_Type":str(df[col].dtype)})
report=pd.DataFrame(rows); report["Missing_Percent"]=(report.Missing_Count/len(df)*100).round(2)
dest=ROOT/"reports/data_quality_report.csv"; dest.parent.mkdir(parents=True,exist_ok=True)
report.to_csv(dest,index=False); print(report.to_string(index=False)); print("Saved:",dest)
