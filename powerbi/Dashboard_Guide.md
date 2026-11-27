# Dashboard build plan
## Page 1: HR Overview
KPI cards: Total Employees, Average Salary, Maximum Salary, Department Count.
Charts: headcount by department (bar), average salary by department (column), status distribution (donut).
Slicers: Department, Location, Employment Status.

## Page 2: Salary Analysis
Charts: salary average by department; employee count by salary band.
Table: Employee Name, Department, Job Title, Salary, Salary Band.
Top 10 salary earners visual filter. Slicers: Department, Salary Band, Location.

## Page 3: Hiring Trends
Line chart: count of Employee_ID by Hire_Date (month).
Column chart: hiring by department.
Matrix: Department × Hire Year. Slicers: Hire_Date, Department, Location.

## Page 4: Data Quality (optional)
Import `reports/data_quality_report.csv` as a separate table and chart missing counts/percentages.
Include a note on the cleaning decisions applied.
