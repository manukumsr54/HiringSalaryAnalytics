-- =============================================
-- 1. RANK ALL EMPLOYEES BY SALARY
-- =============================================

SELECT
    employee_name,
    department,
    salary,
    RANK() OVER (ORDER BY salary DESC) AS salary_rank
FROM employees;


-- =============================================
-- 2. RANK EMPLOYEES WITHIN EACH DEPARTMENT
-- =============================================

SELECT
    employee_name,
    department,
    salary,
    RANK() OVER (
        PARTITION BY department
        ORDER BY salary DESC
    ) AS department_rank
FROM employees
ORDER BY department, department_rank;


-- =============================================
-- 3. DENSE RANK WITHIN EACH DEPARTMENT
-- =============================================

SELECT
    employee_name,
    department,
    salary,
    DENSE_RANK() OVER (
        PARTITION BY department
        ORDER BY salary DESC
    ) AS dense_rank
FROM employees
ORDER BY department, dense_rank;


-- =============================================
-- 4. TOP 3 HIGHEST-PAID EMPLOYEES IN EACH DEPARTMENT
-- =============================================

WITH ranked_employees AS (
    SELECT
        employee_name,
        department,
        job_title,
        salary,
        RANK() OVER (
            PARTITION BY department
            ORDER BY salary DESC
        ) AS salary_rank
    FROM employees
)

SELECT *
FROM ranked_employees
WHERE salary_rank <= 3
ORDER BY department, salary_rank;