-- =============================================
-- 1. DEPARTMENT SALARY SUMMARY
-- =============================================

CREATE VIEW IF NOT EXISTS department_salary_summary AS
SELECT
    department,
    COUNT(*) AS employee_count,
    ROUND(AVG(salary), 2) AS average_salary,
    MIN(salary) AS minimum_salary,
    MAX(salary) AS maximum_salary
FROM employees
GROUP BY department;


-- =============================================
-- 2. DEPARTMENT HIRING SUMMARY
-- =============================================

CREATE VIEW IF NOT EXISTS department_hiring_summary AS
SELECT
    department,
    COUNT(*) AS total_hires
FROM employees
GROUP BY department;


-- =============================================
-- 3. YEARLY HIRING TREND
-- =============================================

CREATE VIEW IF NOT EXISTS yearly_hiring_trend AS
SELECT
    strftime('%Y', hire_date) AS hiring_year,
    COUNT(*) AS total_hires
FROM employees
GROUP BY hiring_year
ORDER BY hiring_year;


-- =============================================
-- 4. EMPLOYEE SALARY RANKING
-- =============================================

CREATE VIEW IF NOT EXISTS employee_salary_ranking AS
SELECT
    employee_id,
    employee_name,
    department,
    job_title,
    salary,
    RANK() OVER (
        PARTITION BY department
        ORDER BY salary DESC
    ) AS department_salary_rank
FROM employees;