import os
from mysql.connector import Error
from config import create_server_connection, get_db_connection, DB_NAME

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCHEMA_DIR = os.path.join(BASE_DIR, "schema")

CREATE_TABLES_SQL = os.path.join(SCHEMA_DIR, "create_tables.sql")
INSERT_DATA_SQL = os.path.join(SCHEMA_DIR, "insert_data.sql")

def run_sql_file(cursor, file_path):
    """Reads and executes SQL statements from a .sql file."""
    print(f"Running SQL file: {file_path}")
    with open(file_path, "r") as f:
        sql_commands = f.read()

    # MySQL connector executes only one statement at a time → need splitting
    statements = sql_commands.split(";")
    for stmt in statements:
        stmt = stmt.strip()
        if stmt:
            try:
                cursor.execute(stmt)
            except Error as e:
                print(f"Error executing SQL: {stmt[:80]}... \n{e}")

def ensure_database():
    """Ensure the target database exists."""
    try:
        conn = create_server_connection()
        cursor = conn.cursor()

        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
        cursor.execute(f"USE {DB_NAME}")

        conn.commit()
        cursor.close()
        conn.close()
        print(f"Database '{DB_NAME}' is ready.")

    except Error as e:
        print("Error ensuring database:", e)
        raise

def setup_database():
    """Creates tables and inserts base data."""
    ensure_database()

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Run create tables SQL
        run_sql_file(cursor, CREATE_TABLES_SQL)

        # Run insert data SQL
        run_sql_file(cursor, INSERT_DATA_SQL)

        conn.commit()
        cursor.close()
        conn.close()

        print("DATABASE SETUP COMPLETE — Tables created and sample data inserted.\n")

    except Error as e:
        print("ERROR during db setup:", e)
        raise

if __name__ == "__main__":
    setup_database()