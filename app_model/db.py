from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().parent.parent / "DATA" / "app.db"

def connect_db(db_path=DB_PATH):
    """ Connect to the SQLite database and return the connection."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    return conn
def create_tables(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)
    conn.commit()
    