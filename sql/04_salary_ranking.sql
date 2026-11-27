-- RANK: ties share rank; next rank can skip.
SELECT employee_id, employee_name, department, salary,
       RANK() OVER(ORDER BY salary DESC) salary_rank
FROM employees ORDER BY salary_rank, employee_id;

-- DENSE_RANK: ties share rank; no gaps.
SELECT employee_id, employee_name, department, salary,
       DENSE_RANK() OVER(ORDER BY salary DESC) dense_salary_rank
FROM employees ORDER BY dense_salary_rank, employee_id;

-- Rank within each department.
SELECT employee_id, employee_name, department, salary,
       RANK() OVER(PARTITION BY department ORDER BY salary DESC) department_rank
FROM employees ORDER BY department, department_rank;

-- Top three distinct salary ranks per department (ties included).
SELECT * FROM (
 SELECT employee_id, employee_name, department, salary,
        DENSE_RANK() OVER(PARTITION BY department ORDER BY salary DESC) salary_rank
 FROM employees
) WHERE salary_rank<=3 ORDER BY department,salary_rank;
