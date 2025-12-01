Workforce Compliance and Payroll Anomaly Engine

This project implements a rule-based system that analyzes employee attendance, salary components, and leave patterns to detect payroll inconsistencies and HR compliance issues. The system is designed to mimic the type of automated validations used inside enterprise HRIS platforms such as Workday, SAP HCM, and Oracle HRMS, but in a lightweight and developer-friendly architecture.

The core idea behind this project is to evaluate data through rules that are stored and managed directly inside the database. This makes the system flexible, easy to update, and closer to how real compliance engines are structured in production environments.

1. Project Overview

Instead of building another CRUD application, this project focuses on the logic that sits behind HR and payroll systems:

validating time entries

checking salary consistency

ensuring policy adherence

detecting anomalies before payroll processing

The engine supports both SQL-driven rules and Python-driven rules. SQL rules execute directly from the database, while Python rules handle logic that is too complex or unreadable to express in SQL.

The output includes generated reports summarizing all violations, making it useful for auditing or analytics workflows.

2. Features
Dynamic Rule Evaluation

Rules are stored in a database table and can be added or edited without changing Python code.

SQL rules run dynamically using stored query strings.

Python rules are triggered via rule markers and handle logic that SQL would overcomplicate (e.g., detecting consecutive leave sequences).

Structured HR Database Schema

The project contains a normalized MySQL data model with referential integrity and carefully chosen ON DELETE/UPDATE rules. Tables include:

departments

employees

attendance

salary components

leave records

payroll rules

violations

This mirrors the structure typically used in payroll and HR systems.

End-to-End Reporting

The engine generates two outputs inside the reports/ directory:

a CSV report containing all detected violations

a text-based summary report that reorganizes findings by severity and employee

These reports can be reused for visualization, audit trails, or downstream analytics.

Extensible Architecture

The system is designed so additional rules or data sources can be integrated easily.
Adding a new SQL rule only requires inserting a row into the payroll_rules table.
Adding a new Python rule only requires adding a marker and a corresponding handler.

3. Project Structure
workforce_compliance/
│
├── config.py                 # Loads MySQL credentials from .env
├── db_setup.py               # Creates schema and inserts initial data
├── rule_engine.py            # Evaluates SQL and Python compliance rules
├── report_generator.py       # Produces CSV and text reports
│
├── schema/
│   ├── create_tables.sql     # MySQL schema definition
│   └── insert_data.sql       # Sample employee and attendance data
│
└── reports/                  # Auto-generated compliance and anomaly reports

4. Getting Started
Install dependencies
pip install mysql-connector-python pandas python-dotenv

Set up environment variables

Create a .env file in the root directory:

WC_MYSQL_HOST=localhost
WC_MYSQL_PORT=3306
WC_MYSQL_USER=root
WC_MYSQL_PASS=
WC_DB_NAME=workforce_compliance

Create tables and insert base data
python db_setup.py

Run the compliance engine and generate reports
python report_generator.py


Reports will appear in the reports/ folder.

5. Why I Built This

I wanted to work on something that goes beyond typical beginner projects and reflects real-world backend logic. Payroll and HR systems rely heavily on rule engines to detect inconsistencies and enforce policies. Re-creating a simplified version provided hands-on experience with:

MySQL schema design

hybrid SQL-Python rule execution

data quality checks

automated reporting

backend engineering concepts used in enterprise software

It also helped me think about how compliance logic is structured, executed, and maintained in large systems.

6. Technologies Used

Python

MySQL

Pandas

Python-dotenv

SQL (window functions, aggregations, joins)