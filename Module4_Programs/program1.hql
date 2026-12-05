CREATE DATABASE IF NOT EXISTS company_db;
USE company_db;

CREATE TABLE IF NOT EXISTS employees (
    emp_id INT,
    emp_name STRING,
    department STRING,
    salary DOUBLE
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE;

INSERT INTO TABLE employees VALUES
(1, 'Asha', 'IT', 60000),
(2, 'Ravi', 'HR', 45000),
(3, 'Meena', 'Finance', 75000),
(4, 'Kiran', 'IT', 50000),
(5, 'Priya', 'Sales', 65000);

SELECT * FROM employees;

SELECT * FROM employees WHERE salary > 50000;
