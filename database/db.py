import os
import sqlite3

DB_PATH = "data/recruitment.db"

def get_connection():
    # Automatically create the data folder if it doesn't exist
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row

    return conn




