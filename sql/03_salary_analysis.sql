-- Department average salary
SELECT department, ROUND(AVG(salary),2) avg_salary
FROM employees GROUP BY department ORDER BY avg_salary DESC;

-- Headcount and salary range by department
SELECT department, COUNT(*) employee_count, ROUND(AVG(salary),2) avg_salary,
       MIN(salary) min_salary, MAX(salary) max_salary
FROM employees GROUP BY department ORDER BY employee_count DESC;

-- Salary band distribution
SELECT salary_band, COUNT(*) employee_count
FROM employees GROUP BY salary_band ORDER BY employee_count DESC;

-- Top 10 earners
SELECT employee_id, employee_name, department, job_title, salary
FROM employees ORDER BY salary DESC FETCH FIRST 10 ROWS ONLY;
