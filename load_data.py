"""main script to load data and display records"""
import pandas as pd
import bcrypt
import sqlite3
from app_model.users import register_user,login_user
from app_model.db import connect_db
from pathlib import Path

from app_model.records import load_csv, get_data_as_dataframe
DB_PATH = Path(__file__).parent / "DATA" / "app.db"

def generate_hash(password: str)-> str:
    """Generate a hashed password using bcrypt"""
    salt = bcrypt.gensalt()
    binary_password = password.encode("utf-8")
    hashed_password = bcrypt.hashpw(binary_password, salt)
    return hashed_password.decode("utf-8")

def is_valid_hash(password, hashed):
    """Check if the provided password matches the hashed."""
    binary_password = password.encode("utf-8")
    binary_hashed = hashed.encode("utf-8")
    return bcrypt.checkpw(binary_password,binary_hashed)



  


