CREATE OR REPLACE VIEW department_salary_summary AS
SELECT department, COUNT(*) employee_count, ROUND(AVG(salary),2) avg_salary,
       MIN(salary) min_salary, MAX(salary) max_salary
FROM employees GROUP BY department;

CREATE OR REPLACE VIEW monthly_hiring_summary AS
SELECT TO_CHAR(hire_date,'YYYY-MM') hire_month, COUNT(*) hires
FROM employees GROUP BY TO_CHAR(hire_date,'YYYY-MM');

CREATE OR REPLACE VIEW employee_salary_rankings AS
SELECT employee_id, employee_name, department, salary,
       RANK() OVER(ORDER BY salary DESC) salary_rank,
       DENSE_RANK() OVER(ORDER BY salary DESC) dense_salary_rank
FROM employees;
