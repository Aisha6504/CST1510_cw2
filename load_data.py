from pathlib import Path
import bcrypt
import sqlite3
from app_model.db import connect_db
from app_model.users import register_user
import pandas as pd
from app_model.records import get_data_as_dataframe


if __name__ == "__main__":
    conn = connect_db()
    data = get_data_as_dataframe
    print(data.head())
    
  


