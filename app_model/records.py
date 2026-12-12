from pathlib import Path
import pandas as pd
import sqlite3
PATH = Path(__file__).resolve().parent.parent / "DATA" / "raw.csv"

def load_csv(conn,csv_path = PATH):
    """Load a csv file into database"""
    df = pd.read_csv(csv_path)
    df.to_sql('records', conn, if_exists='replace', index=False)
    print(f"Loaded{len(df)}rows into the database.")
    return True,"CSV data loaded into database."
    
def get_data_as_dataframe(conn):
    """Retrive all records from database."""
    query = "SELECT * FROM records"

    df = pd.read_sql_query(query,conn)
    return df

def create_record(conn, country, continent, cases, deaths, population):
    """Insert a single country record into the records table."""
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO records (country, continent, cases, deaths, population)
        VALUES (?, ?, ?, ?, ?)
        """,
        (country, continent, cases, deaths, population),
    )
    conn.commit()
    return cursor.lastrowid


def update_record_cases(conn, country, cases, deaths):
    """Update cases and deaths for a matching country record."""
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE records
        SET cases = ?, deaths = ?
        WHERE country = ?
        """,
        (cases, deaths, country),
    )
    conn.commit()
    return cursor.rowcount


def delete_record_by_country(conn, country):
    """Delete a record matching the specified country."""
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM records WHERE country = ?",
        (country,),
    )
    conn.commit()
    return cursor.rowcount

#____class------
class CovidData:
    def __init__(self, conn):
        self.conn = conn
    def load_data(self):
        return load_csv(self.conn)

    def get_data(self):
        return get_data_as_dataframe(self.conn)


