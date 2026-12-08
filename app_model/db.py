from pathlib import Path
import sqlite3

DB_PATH =  Path(__file__).parent / "DATA" / "app.db"

def connect_db(db_path=DB_PATH):
    """ Connect to the SQLite database and return the connection."""
    conn = sqlite3.connect(db_path)
    return conn