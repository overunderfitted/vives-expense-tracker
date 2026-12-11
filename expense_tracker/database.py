"""Database connection and table creation."""
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from .config import DB_PATH


@contextmanager
def get_connection():
    """Open a connection, commit if the block succeeds, and always close it."""
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row  # rows can be read by column name
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def create_tables():
    with get_connection() as connection:
        connection.executescript("""
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                monthly_budget REAL NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category_id INTEGER NOT NULL REFERENCES categories(id),
                amount REAL NOT NULL CHECK (amount > 0),
                description TEXT,
                date TEXT NOT NULL
            );
        """)
