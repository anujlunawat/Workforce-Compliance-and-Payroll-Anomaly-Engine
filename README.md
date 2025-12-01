<h1>Workforce Compliance and Payroll Anomaly Engine</h1>

<p>
This project implements a rule-based system that analyzes employee attendance, salary components, and leave patterns to detect payroll inconsistencies and HR compliance issues. The system is designed to mimic the type of automated validations used inside enterprise HRIS platforms, but in a lightweight and developer-friendly architecture.
</p>

<h2>1. Project Overview</h2>
<p>
The focus of this project is backend logic rather than basic CRUD operations. All rules are stored 
in a MySQL table, and the engine dynamically executes them to detect violations. SQL rules run directly, 
while Python handlers interpret rules that involve patterns or sequences that SQL would complicate 
(e.g., checking for consecutive leave days).
</p>

<h2>2. Features</h2>
<ul>
  <li><strong>Dynamic rule evaluation:</strong> Rules are stored in the database and can be updated without editing code.</li>
  <li><strong>Hybrid rule processing:</strong> SQL-based rules run directly; Python rules handle more complex cases.</li>
  <li><strong>Structured MySQL schema:</strong> Includes departments, employees, attendance, leave records, salary components, rules, and violations.</li>
  <li><strong>Automated reporting:</strong> Generates CSV and text-based summaries in the <code>reports/</code> directory.</li>
  <li><strong>Extensible design:</strong> Adding a new rule only requires inserting it into the database.</li>
</ul>

<h2>3. Project Structure</h2>
<pre>
workforce_compliance/
├── .env
├── .gitignore
├── config.py
├── db_setup.py
├── rule_engine.py
├── report_generator.py
└── schema/
    ├── create_tables.sql
    └── insert_data.sql
</pre>

<h2>4. Getting Started</h2>

<h3>Install dependencies</h3>
<pre>
pip install mysql-connector-python pandas python-dotenv
</pre>

<h3>Create a .env file</h3>
<pre>
WC_MYSQL_HOST=localhost
WC_MYSQL_PORT=3306
WC_MYSQL_USER=root
WC_MYSQL_PASS=
WC_DB_NAME=workforce_compliance
</pre>

<h3>Create tables and insert sample data</h3>
<pre>
python db_setup.py
</pre>

<h3>Run the compliance engine and generate reports</h3>
<pre>
python report_generator.py
</pre>
