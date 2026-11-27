-- Monthly hiring
SELECT TO_CHAR(hire_date,'YYYY-MM') hire_month, COUNT(*) hires
FROM employees GROUP BY TO_CHAR(hire_date,'YYYY-MM') ORDER BY hire_month;

-- Department and year hiring
SELECT department, EXTRACT(YEAR FROM hire_date) hire_year, COUNT(*) hires
FROM employees GROUP BY department, EXTRACT(YEAR FROM hire_date)
ORDER BY hire_year, department;

-- Month with most hires
SELECT hire_month, hires FROM (
 SELECT TO_CHAR(hire_date,'YYYY-MM') hire_month, COUNT(*) hires
 FROM employees GROUP BY TO_CHAR(hire_date,'YYYY-MM')
) ORDER BY hires DESC FETCH FIRST 1 ROW ONLY;
