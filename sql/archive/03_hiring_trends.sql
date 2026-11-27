-- =============================================
-- 1. TOTAL HIRES BY YEAR
-- =============================================

SELECT
    strftime('%Y', hire_date) AS hiring_year,
    COUNT(*) AS total_hires
FROM employees
GROUP BY hiring_year
ORDER BY hiring_year;


-- =============================================
-- 2. TOTAL HIRES BY MONTH
-- =============================================

SELECT
    strftime('%m', hire_date) AS hiring_month,
    COUNT(*) AS total_hires
FROM employees
GROUP BY hiring_month
ORDER BY hiring_month;


-- =============================================
-- 3. MONTHLY HIRING TREND (YEAR + MONTH)
-- =============================================

SELECT
    strftime('%Y-%m', hire_date) AS hiring_period,
    COUNT(*) AS total_hires
FROM employees
GROUP BY hiring_period
ORDER BY hiring_period;


-- =============================================
-- 4. HIRING BY DEPARTMENT AND YEAR
-- =============================================

SELECT
    department,
    strftime('%Y', hire_date) AS hiring_year,
    COUNT(*) AS total_hires
FROM employees
GROUP BY department, hiring_year
ORDER BY hiring_year, total_hires DESC;


-- =============================================
-- 5. DEPARTMENT WITH MOST HIRES
-- =============================================

SELECT
    department,
    COUNT(*) AS total_hires
FROM employees
GROUP BY department
ORDER BY total_hires DESC
LIMIT 1;


-- =============================================
-- 6. HIRING BY YEAR AND QUARTER
-- =============================================

SELECT
    strftime('%Y', hire_date) AS hiring_year,
    CASE
        WHEN CAST(strftime('%m', hire_date) AS INTEGER) BETWEEN 1 AND 3
            THEN 'Q1'
        WHEN CAST(strftime('%m', hire_date) AS INTEGER) BETWEEN 4 AND 6
            THEN 'Q2'
        WHEN CAST(strftime('%m', hire_date) AS INTEGER) BETWEEN 7 AND 9
            THEN 'Q3'
        ELSE 'Q4'
    END AS hiring_quarter,
    COUNT(*) AS total_hires
FROM employees
GROUP BY hiring_year, hiring_quarter
ORDER BY hiring_year, hiring_quarter;