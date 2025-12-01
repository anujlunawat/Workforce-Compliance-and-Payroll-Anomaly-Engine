import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

# Load environment variables
load_dotenv()

MYSQL_HOST = os.getenv("WC_MYSQL_HOST", "localhost")
MYSQL_PORT = int(os.getenv("WC_MYSQL_PORT", 3306))
MYSQL_USER = os.getenv("WC_MYSQL_USER", "root")         # replace or set env var WC_MYSQL_USER
MYSQL_PASS = os.getenv("WC_MYSQL_PASS", "")             # replace or set env var WC_MYSQL_PASS
DB_NAME    = os.getenv("WC_DB_NAME", "workforce_compliance")

def create_server_connection():
    """Connect to MySQL server (no database selected)."""
    try:
        conn = mysql.connector.connect(
            host=MYSQL_HOST, port=MYSQL_PORT,
            user=MYSQL_USER, password=MYSQL_PASS
        )
        return conn
    except Error as e:
        print("Error connecting to MySQL server:", e)
        raise


def get_db_connection():
    """Connect to the workforce_compliance database."""
    try:
        conn = mysql.connector.connect(
            host=MYSQL_HOST, port=MYSQL_PORT,
            user=MYSQL_USER, password=MYSQL_PASS, database=DB_NAME
        )
        return conn
    except Error as e:
        print("Error connecting to MySQL database:", e)
        raise

if __name__ == "__main__":
    # quick check: run this file directly to test credentials
    print("Testing MySQL server connection...")
    try:
        s = create_server_connection()
        print("Connected to MySQL server OK (no DB). Server version:", s.server_info)
        s.close()
    except Exception as e:
        print("Server connection failed:", e)

    print("\nTesting DB connection (workforce_compliance)...")
    try:
        d = get_db_connection()
        print("Connected to DB OK:", d.database)
        d.close()
    except Exception as e:
        print("DB connection failed:", e)