from pathlib import Path
import pandas as pd
import sqlite3

PATH = Path(__file__).parent / "DATA" / "raw.csv"

def load_csv(conn,csv_path = PATH):
    """Load a csv file into database"""
    df = pd.read_csv(csv_path)
    df.to_sql('Covid19',conn, if_exists='replace',index=False)
    return True,"CSV data loaded into database."
    
def get_data_as_dataframe(conn):
    """Retrive all data from covid19 table."""
    query = "SELECT * FROM COVID19"
    df = pd.read_sql_query(query,conn)
    return df
    


