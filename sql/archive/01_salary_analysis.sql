
-- =============================================
-- 1. EMPLOYEE COUNT BY DEPARTMENT
-- =============================================

SELECT
    department,
    COUNT(*) AS employee_count
FROM employees
GROUP BY department
ORDER BY employee_count DESC;


-- =============================================
-- 2. AVERAGE SALARY BY DEPARTMENT
-- =============================================

SELECT
    department,
    ROUND(AVG(salary), 2) AS average_salary
FROM employees
GROUP BY department
ORDER BY average_salary DESC;


-- =============================================
-- 3. COMPLETE DEPARTMENT SALARY SUMMARY
-- =============================================

SELECT
    department,
    COUNT(*) AS employee_count,
    ROUND(AVG(salary), 2) AS average_salary,
    MIN(salary) AS minimum_salary,
    MAX(salary) AS maximum_salary
FROM employees
GROUP BY department
ORDER BY average_salary DESC;


-- =============================================
-- 4. DEPARTMENTS WITH ABOVE-AVERAGE SALARY
-- =============================================

SELECT
    department,
    ROUND(AVG(salary), 2) AS average_salary
FROM employees
GROUP BY department
HAVING AVG(salary) > (
    SELECT AVG(salary)
    FROM employees
)
ORDER BY average_salary DESC;


-- =============================================
-- 5. EMPLOYEES IN EACH DEPARTMENT
-- =============================================

SELECT
    department,
    employee_name,
    job_title,
    salary
FROM employees
ORDER BY department, salary DESC;
