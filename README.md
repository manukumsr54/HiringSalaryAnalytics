# Salary & Hiring Analytics

An end-to-end HR analytics project exploring employee salaries, hiring patterns, workforce distribution, and employment status using Python, SQL, SQLite, and Power BI.

![Python](https://img.shields.io/badge/Python-Data_Analysis-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data_Cleaning-150458?logo=pandas)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)
![Power BI](https://img.shields.io/badge/Power_BI-Dashboard-F2C811?logo=powerbi)
![Status](https://img.shields.io/badge/Project-Completed-success)

---

## Project Overview

Salary & Hiring Analytics is an end-to-end data analytics project designed to analyze employee compensation, departmental workforce distribution, recruitment trends, employee experience, and employment status.

The project transforms raw employee data into a cleaned dataset, stores it in a SQLite database, performs SQL-based analysis, and presents key findings through an interactive Power BI dashboard.

## Problem Statement

Organizations need reliable workforce data to make informed decisions about recruitment, compensation, employee retention, and workforce planning.

This project analyzes employee data to identify salary differences across departments, hiring patterns over time, employee distribution, and workforce status, helping translate raw data into meaningful business insights.

## Objectives

- Analyze employee distribution across departments.
- Compare average salaries across departments.
- Identify the highest- and lowest-paying departments.
- Analyze yearly, monthly, and quarterly hiring trends.
- Examine employment status distribution.
- Compare employee experience across departments.
- Perform salary ranking using SQL window functions.
- Build an interactive Power BI dashboard.
- Generate data-driven HR insights and recommendations.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning, manipulation and analytics |
| SQLite | Database storage |
| SQL | Queries, aggregations, rankings, window functions and views |
| Power BI Desktop | Interactive dashboard visualization |
| Git & GitHub | Version control and project hosting |

## Project Workflow

1. Dataset generation and exploration
2. Data cleaning using Python and Pandas
3. Data quality analysis
4. SQLite database creation
5. SQL analytics and salary ranking
6. Hiring trend analysis
7. SQL view creation
8. Export datasets for Power BI
9. Interactive dashboard development
10. Business insights and recommendations

## Dataset

The project uses a **synthetic employee dataset** created for analytical and educational purposes.

### Dataset Overview

- **470** employee records after cleaning
- **8** departments
- Employee salary and job information
- Hiring dates
- Employment status
- Experience
- Location
- Salary bands

### Dataset Columns

| Column | Description |
|---|---|
| Employee_ID | Unique employee identifier |
| Employee_Name | Employee name |
| Gender | Gender category |
| Department | Employee department |
| Job_Title | Employee designation |
| Salary | Employee salary |
| Hire_Date | Employee hiring date |
| Employment_Status | Current employment status |
| Experience_Years | Years of experience |
| Location | Employee location |
| Salary_Band | Salary category |

## SQL Analysis

SQL was used to perform:

- Employee count by department
- Average, minimum and maximum salary analysis
- Department salary comparisons
- Departments with above-average salaries
- Employee salary ranking
- `RANK()` and `DENSE_RANK()` window functions
- Top-paid employees within departments
- Yearly hiring analysis
- Monthly hiring trends
- Quarterly hiring trends
- Hiring analysis by department
- Reusable SQL views

## Power BI Dashboard

The dashboard provides an interactive overview of workforce and compensation data.

### Key Performance Indicators

- Total Employees
- Average Salary
- Highest Salary
- Total Departments

### Dashboard Visualizations

- Employee distribution by department
- Average salary by department
- Hiring trends over time
- Employment status distribution
- Department slicer
- Gender slicer
- Location slicer

## Dashboard Preview

![Salary & Hiring Analytics Dashboard](screenshots/salary_hiring_dashboard.png)

## Key Business Insights

- **Data Analytics** is the largest department with 74 employees.
- **IT** is the smallest department with 49 employees.
- **Finance** has the highest average salary at approximately ₹13.90 lakh.
- **IT** has the lowest average salary at approximately ₹11.34 lakh.
- The workforce contains 367 active employees, 66 resigned employees, and 37 employees on leave.
- Hiring peaked in **2020**, with 58 hires.
- IT has the highest average experience at approximately 14.22 years.
- Marketing has the lowest average experience at approximately 10.75 years.

> These findings are based on a synthetic dataset and are intended for demonstration and analytical practice.

## HR Recommendations

- Review compensation structures across departments.
- Investigate resignation patterns and potential retention challenges.
- Use workforce distribution to support staffing decisions.
- Analyze hiring trends to improve recruitment planning.
- Encourage mentorship and professional development.
- Benchmark salaries across roles, departments, and experience levels.

## Project Structure

```text
Salary-Hiring-Analytics/
│
├── database/
│   └── hr_analytics.db
│
├── dataset/
│   ├── raw/
│   │   └── employee_data.csv
│   └── cleaned/
│       └── employee_data_cleaned.csv
│
├── documentation/
│   ├── problem_statement.md
│   ├── KPI_definitions.md
│   ├── ER_diagram.md
│   └── business_insights.md
│
├── powerbi/
│   ├── Salary_Hiring_Analytics.pbix
│   ├── Dashboard_Guide.md
│   └── DAX_Measures.md
│
├── python/
│   ├── generate_dataset.py
│   ├── data_cleaning.py
│   ├── data_analysis.py
│   ├── data_quality_report.py
│   ├── create_database.py
│   ├── verify_database.py
│   ├── run_sql.py
│   ├── verify_views.py
│   ├── export_for_powerbi.py
│   └── business_insights.py
│
├── reports/
│   ├── analysis_summary.txt
│   ├── cleaning_summary.txt
│   ├── data_quality_report.csv
│   └── powerbi/
│
├── screenshots/
│   └── salary_hiring_dashboard.png
│
├── sql/
│   ├── 01_create_table.sql
│   ├── 02_load_data.md
│   ├── 03_salary_analysis.sql
│   ├── 04_salary_ranking.sql
│   ├── 05_hiring_trends.sql
│   ├── 06_create_views.sql
│   └── archive/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/satyansh0812/Salary-Hiring-Analytics.git
cd Salary-Hiring-Analytics
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run business insights analysis

```bash
python python/business_insights.py
```

### 4. Verify the database

```bash
python python/verify_database.py
```

### 5. Export datasets for Power BI

```bash
python python/export_for_powerbi.py
```

### 6. Open the dashboard

Open `powerbi/Salary_Hiring_Analytics.pbix` using Power BI Desktop.

## Limitations

- The dataset is synthetic and does not represent an actual organization.
- Findings are based only on the available dataset.
- Employment status counts should not be interpreted as an official attrition rate without a defined reporting period and appropriate workforce denominator.
- The analysis is intended for educational and portfolio demonstration purposes.

## Conclusion

This project demonstrates an end-to-end data analytics workflow using Python, Pandas, SQL, SQLite, and Power BI.

It covers data generation, cleaning, quality analysis, database management, SQL analytics, dashboard creation, and business insight generation—showing how raw data can be transformed into meaningful information for workforce planning and HR decision-making.

---

**Author:** Satyansh Yadav  
**Project:** Salary & Hiring Analytics  
**GitHub:** [satyansh0812](https://github.com/satyansh0812)