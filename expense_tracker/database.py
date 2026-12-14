"""Database connection and tables."""
import os
import sqlite3

from .config import DB_PATH


def get_connection():
    os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)  # make the data folder if needed
    return sqlite3.connect(DB_PATH)


def create_tables():
    connection = get_connection()
    connection.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            monthly_budget REAL NOT NULL DEFAULT 0
        )""")
    connection.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id INTEGER NOT NULL REFERENCES categories(id),
            amount REAL NOT NULL,
            description TEXT,
            date TEXT NOT NULL
        )""")
    connection.commit()
    connection.close()
