CREATE DATABASE IF NOT EXISTS workforce_compliance;
USE workforce_compliance;

-- Disable FK checks for clean re-runs
SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS violations;
DROP TABLE IF EXISTS payroll_rules;
DROP TABLE IF EXISTS leaves;
DROP TABLE IF EXISTS salary_components;
DROP TABLE IF EXISTS attendance;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;

SET FOREIGN_KEY_CHECKS = 1;

-- Department Table
CREATE TABLE departments(
	dept_id INT PRIMARY KEY AUTO_INCREMENT,
    dept_name VARCHAR(100) UNIQUE NOT NULL
);

-- Employees table
CREATE TABLE employees(
	emp_id INT PRIMARY KEY,
    name VARCHAR(100),
    designation VARCHAR(100),
    department_id INT,
    base_salary DECIMAL(12, 2),
    
    CONSTRAINT fk_dept 
		FOREIGN KEY (department_id) 
		REFERENCES departments(dept_id) 
		ON DELETE RESTRICT
        ON UPDATE CASCADE
);

-- Attendance Table
CREATE TABLE attendance(
	att_id INT PRIMARY KEY AUTO_INCREMENT,
    emp_id INT NOT NULL,
    date DATE NOT NULL,
    hours_worked DECIMAL(5,2),
    
    CONSTRAINT emp_fk
    FOREIGN KEY (emp_id)
    REFERENCES employees(emp_id)
    -- delete attendance if employee is deleted (safe)
    ON DELETE CASCADE
    ON UPDATE CASCADE
);

-- Salary Components
CREATE TABLE salary_components(
	comp_id INT PRIMARY KEY AUTO_INCREMENT,
    emp_id INT NOT NULL,
    type VARCHAR(50) NOT NULL,
    amount DECIMAL(12, 2),
    
    CONSTRAINT  emp_sal_fk
    FOREIGN	KEY (emp_id)
	REFERENCES employees(emp_id)
    ON DELETE CASCADE
    ON UPDATE CASCADE
);

-- Leaves
CREATE TABLE leaves (
    leave_id INT PRIMARY KEY AUTO_INCREMENT,
    emp_id INT NOT NULL,
    date DATE NOT NULL,
    leave_type VARCHAR(50),

    CONSTRAINT emp_leave_fk
	FOREIGN KEY (emp_id)
        REFERENCES employees(emp_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- Payroll Rules
-- in this table, we store SQL conditions dynamically
CREATE TABLE payroll_rules (
    rule_id INT PRIMARY KEY AUTO_INCREMENT,
    rule_name VARCHAR(255) NOT NULL,
    condition_sql TEXT NOT NULL,
    severity VARCHAR(50) NOT NULL
);

-- Violations (Detected Issues)
CREATE TABLE violations(
	vio_id INT PRIMARY KEY AUTO_INCREMENT,
    rule_id INT NOT NULL,
    emp_id INT NULL,
    info TEXT,
    detected_at DATE,
    
    CONSTRAINT rule_violation_fk
		FOREIGN KEY (rule_id)
        REFERENCES payroll_rules(rule_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
        
	CONSTRAINT emp_violation_fk
		FOREIGN KEY (emp_id)
        REFERENCES employees(emp_id)
        -- keep violation logs even if the employee is deleted
        ON DELETE SET NULL
        ON UPDATE CASCADE
)
