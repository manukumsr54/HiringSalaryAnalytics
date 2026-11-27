## Import cleaned data into Oracle SQL Developer
1. Run `01_create_table.sql` to create EMPLOYEES.
2. Right-click EMPLOYEES → Import Data.
3. Select `dataset/cleaned/employee_data_cleaned.csv`.
4. Confirm header row and column mappings match the table.
5. Date format should be `YYYY-MM-DD`.
6. Validate:
```sql
SELECT COUNT(*) FROM employees;
SELECT * FROM employees FETCH FIRST 10 ROWS ONLY;
```
