import pandas as pd
from mysql.connector import Error
from datetime import datetime
from config import get_db_connection

def run_sql_rule(conn, rule_id, condition_sql):
    """
    Executes a SQL rule stored in condition_sql and returns a list of violations.
    Each violation is (rule_id, emp_id, info).
    """
    violations = []
    try:
        df = pd.read_sql(condition_sql, conn)

        if df.empty:
            return []

        # If the dataset contains emp_id explicitly
        # our sql queries in condition_sql do contain emp_id
        for _, row in df.iterrows():
            emp = int(row["emp_id"]) if pd.notnull(row["emp_id"]) else None
            # Build info string: all non-emp columns
            info_cols = [f"{col}={row[col]}" for col in df.columns if col != "emp_id"]
            info_str = ", ".join(info_cols) if info_cols else ""
            violations.append((rule_id, emp, info_str))

    except Exception as e:
        # Store the SQL error itself as a violation
        violations.append((rule_id, None, f"SQL_ERROR: {str(e)}"))

    return violations


def run_python_consecutive_leave_rule(conn, rule_id):
    """
    Detects employees with >3 consecutive leave days.
    Equivalent to SQL consecutive date detection, but cleaner in Python.
    """
    df = pd.read_sql("SELECT emp_id, date FROM leaves ORDER BY emp_id, date;", conn)
    violations = []

    if df.empty:
        return violations

    df["date"] = pd.to_datetime(df["date"])

    grouped = df.groupby("emp_id")["date"].apply(list).to_dict()

    for emp_id, dates in grouped.items():
        if len(dates) < 4:
            continue  # cannot have 4 consecutive days

        max_run = 1
        cur_run = 1

        for i in range(1, len(dates)):
            if (dates[i] - dates[i - 1]).days == 1:
                cur_run += 1
                max_run = max(max_run, cur_run)
            else:
                cur_run = 1

        if max_run > 3:
            violations.append((rule_id, emp_id, f"Consecutive leave days: {max_run}"))

    return violations


def run_rule_engine():
    """
    Main rule engine:
    - Fetch rules
    - Execute each (SQL or Python)
    - Write violations to DB
    Returns DataFrame of violations.
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    # Clear previous violations for clean re-runs (optional)
    cursor.execute("DELETE FROM violations;")
    conn.commit()

    # Fetch rules
    cursor.execute("SELECT rule_id, rule_name, condition_sql, severity FROM payroll_rules;")
    rules = cursor.fetchall()

    all_violations = []

    for rule_id, rule_name, condition_sql, severity in rules:
        print(f"\nRunning rule: {rule_name} ({severity})")

        if condition_sql.startswith("PYTHON_CHECK_CONSECUTIVE_LEAVES"):
            # Python-only rule
            v = run_python_consecutive_leave_rule(conn, rule_id)

        else:
            # SQL-based rule
            v = run_sql_rule(conn, rule_id, condition_sql)

        all_violations.extend(v)

    # Insert into violations table
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    insert_sql = """
        INSERT INTO violations (rule_id, emp_id, info, detected_at)
        VALUES (%s, %s, %s, %s)
    """
    cursor.executemany(
        insert_sql, [(r, e, i, now) for (r, e, i) in all_violations]
    )
    conn.commit()

    print(f"\nTotal violations detected: {len(all_violations)}\n")

    # Fetch final violations as DataFrame
    vio_df = pd.read_sql("""
        SELECT v.vio_id, v.rule_id, pr.rule_name, pr.severity,
               v.emp_id, e.name AS emp_name, v.info, v.detected_at
        FROM violations v
        LEFT JOIN payroll_rules pr ON v.rule_id = pr.rule_id
        LEFT JOIN employees e ON v.emp_id = e.emp_id
        ORDER BY FIELD(pr.severity, 'Critical', 'High', 'Medium', 'Low'), rule_id;
    """, conn)

    cursor.close()
    conn.close()

    return vio_df


if __name__ == "__main__":
    df = run_rule_engine()
    # print(df)