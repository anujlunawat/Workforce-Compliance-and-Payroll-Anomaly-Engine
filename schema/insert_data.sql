USE workforce_compliance;

-- Insert Departments
INSERT INTO departments (dept_name) VALUES
('Finance'),
('HR'),
('Engineering'),
('Operations');


-- Department IDs
-- Finance = 1
-- HR = 2
-- Engineering = 3
-- Operations = 4


-- Insert Employees
INSERT INTO employees VALUES
(101, 'Asha Singh', 'Analyst',       1, 40000),
(102, 'Rohit Kumar', 'Associate',    2, 35000),
(103, 'Sneha Patel', 'Developer',    3, 50000),
(104, 'Vikram Rao', 'Developer',     3, 50000),
(105, 'Meera Nair', 'Manager',       1, 80000),
(106, 'Karan Jain', 'Analyst',       2, 38000),
(107, 'Pooja Rao', 'Associate',      3, 36000),
(108, 'Aditya Verma', 'Analyst',     4, 37000),
(109, 'Nandini Iyer', 'Developer',   3, 52000),
(110, 'Sahil Mehta', 'Analyst',      1, 41000),
(111, 'Rina Das', 'Associate',       2, 34000),
(112, 'Tarun Bose', 'Analyst',       1, 39000);


-- Insert Attendance (22 days, with anomalies)

-- Normal pattern: 8–9 hours*
-- Sneha (103) anomaly: 14h on days 5,6,7
-- Pooja (107) anomaly: 2h on days 2,3,4
-- Tarun (112) anomaly: 13h on days 10,11,12

-- SET a start date
SET @start := '2025-11-01';

-- Sneha (103) anomalies
INSERT INTO attendance(emp_id, date, hours_worked) VALUES
(103, DATE_ADD(@start, INTERVAL 5 DAY), 14),
(103, DATE_ADD(@start, INTERVAL 6 DAY), 14),
(103, DATE_ADD(@start, INTERVAL 7 DAY), 14);

-- Pooja (107) anomalies
INSERT INTO attendance(emp_id, date, hours_worked) VALUES
(107, DATE_ADD(@start, INTERVAL 2 DAY), 2),
(107, DATE_ADD(@start, INTERVAL 3 DAY), 2),
(107, DATE_ADD(@start, INTERVAL 4 DAY), 2);

-- Tarun (112) anomalies
INSERT INTO attendance(emp_id, date, hours_worked) VALUES
(112, DATE_ADD(@start, INTERVAL 10 DAY), 13),
(112, DATE_ADD(@start, INTERVAL 11 DAY), 13),
(112, DATE_ADD(@start, INTERVAL 12 DAY), 13);

-- Normal sample days (you can add more later)
INSERT INTO attendance(emp_id, date, hours_worked) VALUES
(101, DATE_ADD(@start, INTERVAL 0 DAY), 9),
(102, DATE_ADD(@start, INTERVAL 0 DAY), 8),
(104, DATE_ADD(@start, INTERVAL 0 DAY), 8.5),
(105, DATE_ADD(@start, INTERVAL 0 DAY), 8.5);


-- Insert Salary Components

INSERT INTO salary_components(emp_id, type, amount) VALUES
(101, 'base', 40000), (101, 'bonus', 2000), (101, 'deduction', -1500),
(102, 'base', 35000), (102, 'deduction', -2000),
(103, 'base', 50000), (103, 'overtime', 7000),
(104, 'base', 50000), (104, 'deduction', -500),
(105, 'base', 80000),
(106, 'base', 38000), (106, 'deduction', -100),
(107, 'base', 36000), (107, 'deduction', -500),
(108, 'base', 37000), (108, 'deduction', -1000),
(109, 'base', 52000),
(110, 'base', 41000),
(111, 'base', 34000),
(112, 'base', 39000), (112, 'deduction', -40000);


-- Insert Leaves (with consecutive anomalies)

INSERT INTO leaves(emp_id, date, leave_type) VALUES
(103, DATE_ADD(@start, INTERVAL 3 DAY), 'Sick'),
(103, DATE_ADD(@start, INTERVAL 4 DAY), 'Sick'),
(103, DATE_ADD(@start, INTERVAL 5 DAY), 'Sick'),

(108, DATE_ADD(@start, INTERVAL 8 DAY), 'Unpaid'),
(108, DATE_ADD(@start, INTERVAL 9 DAY), 'Unpaid'),
(108, DATE_ADD(@start, INTERVAL 10 DAY), 'Unpaid'),
(108, DATE_ADD(@start, INTERVAL 11 DAY), 'Unpaid'),

(111, DATE_ADD(@start, INTERVAL 15 DAY), 'Casual');


-- Insert Payroll Rules (Dynamic SQL)

INSERT INTO payroll_rules(rule_name, condition_sql, severity) VALUES
('Excessive Monthly Hours',
 'SELECT emp_id, SUM(hours_worked) AS total_hours FROM attendance GROUP BY emp_id HAVING SUM(hours_worked) > 200',
 'High'),

('Very Low Monthly Hours',
 'SELECT emp_id, SUM(hours_worked) AS total_hours FROM attendance GROUP BY emp_id HAVING SUM(hours_worked) < 100',
 'Medium'),

('Negative Net Salary',
 'SELECT emp_id, SUM(amount) AS net_salary FROM salary_components GROUP BY emp_id HAVING SUM(amount) < 0',
 'Critical'),

('High Single-Day Hours',
 'SELECT emp_id, date, hours_worked FROM attendance WHERE hours_worked > 12',
 'High'),

-- Python-only rule
('Excessive Consecutive Leaves (Python)',
 'PYTHON_CHECK_CONSECUTIVE_LEAVES>3',
 'Medium');

-- WITH t AS (
--   SELECT
--     emp_id,
--     date,
--     FIRST_VALUE(date)  OVER (PARTITION BY emp_id ORDER BY date ASC ROWS BETWEEN 3 PRECEDING AND CURRENT ROW) AS start_dt,
--     LAST_VALUE(date)   OVER (PARTITION BY emp_id ORDER BY date ASC ROWS BETWEEN 3 PRECEDING AND CURRENT ROW) AS end_dt,
--     COUNT(*)           OVER (PARTITION BY emp_id ORDER BY date ASC ROWS BETWEEN 3 PRECEDING AND CURRENT ROW) AS window_count
--   FROM leaves
-- )
-- SELECT DISTINCT *
-- FROM t
-- WHERE window_count = 4
--   AND DATEDIFF(end_dt, start_dt) = 3;
