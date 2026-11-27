from pathlib import Path
import csv, random
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dataset/raw/employee_data.csv"
random.seed(42)
departments = ["IT", "HR", "Finance", "Marketing", "Sales", "Operations", "Customer Support", "Data Analytics"]
job_titles = {
 "IT":["Software Engineer","System Administrator","IT Manager","QA Engineer"],
 "HR":["HR Executive","Recruiter","HR Manager"],
 "Finance":["Accountant","Financial Analyst","Finance Manager"],
 "Marketing":["Marketing Executive","Content Strategist","Marketing Manager"],
 "Sales":["Sales Executive","Sales Manager","Account Manager"],
 "Operations":["Operations Executive","Operations Manager","Logistics Coordinator"],
 "Customer Support":["Support Associate","Support Lead"],
 "Data Analytics":["Data Analyst","BI Analyst","Data Engineer"]
}
locations=["Ghaziabad","Noida","Delhi","Gurugram","Lucknow","Pune","Bengaluru"]
genders=["Female","Male","Non-binary","Prefer not to say"]
today=date.today()
rows=[]
for i in range(1,501):
    d=random.choice(departments)
    rows.append({
      "Employee_ID":f"EMP{i:04}","Employee_Name":f"Employee {i:03}",
      "Gender":random.choice(genders),"Department":d,"Job_Title":random.choice(job_titles[d]),
      "Salary":random.randint(300000,2200000),"Hire_Date":(today-timedelta(days=random.randint(0,3650))).isoformat(),
      "Employment_Status":random.choices(["Active","Resigned","On Leave"],[80,15,5])[0],
      "Experience_Years":random.randint(0,25),"Location":random.choice(locations)
    })
# Intentionally inject issues for data-cleaning practice.
for ix in random.sample(range(500),8): rows[ix]["Salary"]=""
for ix in random.sample(range(500),5): rows[ix]["Department"]=""
for ix in random.sample(range(500),4): rows[ix]["Employee_Name"]=""
for ix in random.sample(range(500),5): rows[ix]["Salary"]=-random.randint(10000,100000)
for ix in random.sample(range(500),4): rows[ix]["Hire_Date"]=(today+timedelta(days=random.randint(1,400))).isoformat()
for ix in random.sample(range(500),5): rows[ix]["Employee_ID"]=rows[random.randrange(500)]["Employee_ID"]
OUT.parent.mkdir(parents=True,exist_ok=True)
with OUT.open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print("Created raw dataset:",OUT,"rows:",len(rows))
