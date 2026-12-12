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
#____class------
class CovidData:
    def __init__(self, conn):
        self.conn = conn
    def load_data(self):
        return load_csv(self.conn)

    def get_data(self):
        return get_data_as_dataframe(self.conn)


