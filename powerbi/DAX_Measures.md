Assumed imported table name: `employee_data_cleaned`.

```DAX
Total Employees = DISTINCTCOUNT(employee_data_cleaned[Employee_ID])
Average Salary = AVERAGE(employee_data_cleaned[Salary])
Maximum Salary = MAX(employee_data_cleaned[Salary])
Minimum Salary = MIN(employee_data_cleaned[Salary])
Department Count = DISTINCTCOUNT(employee_data_cleaned[Department])
Total Hiring = COUNT(employee_data_cleaned[Employee_ID])
Salary Gap = [Maximum Salary] - [Minimum Salary]
Monthly Hires = COUNT(employee_data_cleaned[Employee_ID])
```

Salary-band measures:
```DAX
Low Salary Employees = CALCULATE([Total Employees], employee_data_cleaned[Salary_Band] = "Low")
Medium Salary Employees = CALCULATE([Total Employees], employee_data_cleaned[Salary_Band] = "Medium")
High Salary Employees = CALCULATE([Total Employees], employee_data_cleaned[Salary_Band] = "High")
Premium Salary Employees = CALCULATE([Total Employees], employee_data_cleaned[Salary_Band] = "Premium")
```
Format salary as Indian Rupee (INR) where appropriate.
