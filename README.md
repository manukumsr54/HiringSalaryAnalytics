# Salary & Hiring Analytics

## Project Overview

Salary & Hiring Analytics is a data analytics project designed to analyze employee salary patterns, workforce distribution, hiring trends, and employment status across departments.

The project uses Python for data cleaning and analysis, SQLite for database management and SQL analytics, and Power BI for interactive dashboard visualization.

## Problem Statement

Organizations need a clear understanding of their workforce to make informed decisions about recruitment, compensation, employee retention, and workforce planning. This project analyzes employee data to identify salary differences across departments, hiring patterns over time, employee distribution, and workforce status.

## Objectives

- Analyze employee distribution across departments.
- Compare average salaries between departments.
- Identify the highest and lowest paying departments.
- Analyze yearly hiring trends.
- Examine employment status distribution.
- Compare employee experience across departments.
- Present findings through an interactive Power BI dashboard.

## Tech Stack

- **Python** – Data cleaning and analysis
- **Pandas** – Data manipulation and analysis
- **SQLite** – Database storage
- **SQL** – Queries, aggregations, ranking, window functions and views
- **Power BI Desktop** – Dashboard visualization
- **Git & GitHub** – Version control and project hosting

## Project Workflow

1. Dataset generation and exploration
2. Data cleaning using Python and Pandas
3. Data quality analysis
4. Database creation using SQLite
5. SQL analytics and ranking
6. SQL view creation
7. Export datasets for Power BI
8. Dashboard development
9. Business insights and recommendations

## Dataset

The project uses a synthetic employee dataset.

After data cleaning, the dataset contains:

- **470 employee records**
- **8 departments**
- Employee salary and job information
- Hiring dates
- Employment status
- Experience
- Location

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
| Employment_Status | Employment status |
| Experience_Years | Years of experience |
| Location | Employee location |
| Salary_Band | Salary category |

## SQL Analysis

SQL was used to perform:

- Employee count by department
- Average, minimum and maximum salaries
- Salary comparisons between departments
- Above-average salary analysis
- Employee salary ranking
- RANK() and DENSE_RANK() window functions
- Top-paid employees by department
- Yearly, monthly and quarterly hiring trends
- Reusable SQL views

## Power BI Dashboard

The dashboard contains:

- Total Employees KPI
- Average Salary KPI
- Highest Salary KPI
- Total Departments KPI
- Employee distribution by department
- Average salary by department
- Hiring trend over time
- Employment status distribution
- Department, gender and location slicers

## Key Business Insights

- Data Analytics is the largest department with 74 employees.
- IT is the smallest department with 49 employees.
- Finance has the highest average salary at approximately ₹13.90 lakh.
- IT has the lowest average salary at approximately ₹11.34 lakh.
- 367 employees are active, 66 are resigned and 37 are on leave.
- Hiring peaked in 2020 with 58 hires.
- IT has the highest average experience at 14.22 years.
- Marketing has the lowest average experience at 10.75 years.

## HR Recommendations

- Review departmental salary structures.
- Investigate resignation patterns and retention challenges.
- Use employee distribution for workforce planning.
- Analyze hiring trends for future recruitment planning.
- Introduce mentorship and professional development programs.
- Compare salaries across roles, departments and experience levels.

## Project Structure

```text
Salary-Hiring-Analytics/
│
├── dataset/
│   ├── raw/
│   └── cleaned/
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
├── sql/
│   ├── 01_salary_analysis.sql
│   ├── 02_salary_ranking.sql
│   ├── 03_hiring_trends.sql
│   └── 04_create_views.sql
│
├── database/
│   └── hr_analytics.db
│
├── powerbi/
│   └── Salary_Hiring_Analytics.pbix
│
├── reports/
│   └── powerbi/
│
├── documentation/
│   ├── problem_statement.md
│   ├── KPI_definitions.md
│   ├── ER_diagram.md
│   └── business_insights.md
│
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Salary-Hiring-Analytics.git
cd Salary-Hiring-Analytics
```

### 2. Install dependencies

```bash
pip install pandas
```

### 3. Run the analysis

```bash
python python/business_insights.py
```

### 4. Run database scripts

```bash
python python/create_database.py
python python/verify_database.py
```

### 5. Export datasets for Power BI

```bash
python python/export_for_powerbi.py
```

### 6. Open the dashboard

Open the Power BI `.pbix` file using Power BI Desktop.

## Limitations

- The dataset is synthetic and does not represent a real organization's employees.
- Findings are based on the available dataset and may not represent actual HR conditions.
- Employment status counts should not be interpreted as an official attrition rate without a defined reporting period and appropriate workforce denominator.

## Conclusion

This project demonstrates the application of Python, SQL, SQLite, and Power BI to an HR analytics problem. It transforms raw employee data into structured information, analytical results, visual insights, and recommendations that can support workforce planning and HR decision-making.

---

**Author:** Satyansh Yadav  
**Project:** Salary & Hiring Analytics
