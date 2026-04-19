import sqlite3

def get_connection():
    conn = sqlite3.connect("ml_system.db")
    return conn