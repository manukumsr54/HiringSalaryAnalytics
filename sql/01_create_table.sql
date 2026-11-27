CREATE TABLE employees (
 employee_id VARCHAR2(20) PRIMARY KEY,
 employee_name VARCHAR2(100) NOT NULL,
 gender VARCHAR2(30),
 department VARCHAR2(60) NOT NULL,
 job_title VARCHAR2(100),
 salary NUMBER(12,2) CHECK (salary > 0),
 hire_date DATE,
 employment_status VARCHAR2(30),
 experience_years NUMBER(3),
 location VARCHAR2(60),
 salary_band VARCHAR2(20)
);
