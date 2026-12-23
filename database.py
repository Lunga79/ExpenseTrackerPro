import sqlite3
import os

# Finds the safe, writable AppData folder on the user's computer
app_data_dir = os.environ.get("APPDATA")

# Creates a dedicated, safe subfolder for your application
safe_db_folder = os.path.join(app_data_dir, "ExpenseTrackerPro")

os.makedirs(safe_db_folder, exist_ok=True)

# Points directly to the safe path for your finance database file
db_path = os.path.join(safe_db_folder, "finance.db")

conn = sqlite3.connect(db_path, check_same_thread=False)
cursor = conn.cursor()


def init_db():

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        currency TEXT,
        budget REAL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        category TEXT,
        amount REAL,
        date TEXT
    )
    """)

    conn.commit()
