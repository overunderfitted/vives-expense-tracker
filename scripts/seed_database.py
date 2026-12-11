"""Fill the database with example data.

Run from the project root:
    python -m scripts.seed_database           # only seeds an empty database
    python -m scripts.seed_database --reset   # deletes all data first, then seeds
"""
import sys
from datetime import date, timedelta

from expense_tracker.database import create_tables, get_connection
from expense_tracker.models import Category, Expense
from expense_tracker.repositories import CategoryRepository, ExpenseRepository

CATEGORIES = [
    ("Groceries", 300),
    ("Transport", 100),
    ("Rent", 650),
    ("Entertainment", 80),
    ("Eating out", 120),
]

# (category, amount, description, days ago)
EXPENSES = [
    ("Groceries", 45.20, "Weekly shopping", 2),
    ("Groceries", 12.75, "Bakery", 5),
    ("Groceries", 63.10, "Supermarket", 9),
    ("Transport", 25.00, "Train ticket", 3),
    ("Transport", 50.00, "Fuel", 12),
    ("Rent", 650.00, "Monthly rent", 6),
    ("Entertainment", 14.99, "Streaming subscription", 1),
    ("Entertainment", 32.00, "Cinema", 8),
    ("Eating out", 18.50, "Pizza", 4),
    ("Eating out", 9.80, "Lunch on campus", 7),
    ("Eating out", 42.00, "Restaurant with friends", 35),
]


def clear_database():
    """Delete all data so the database is empty."""
    create_tables()
    with get_connection() as connection:
        connection.execute("DELETE FROM expenses")
        connection.execute("DELETE FROM categories")
        connection.execute("DELETE FROM sqlite_sequence")  # restart ids at 1
    print("Database cleared.")


def seed(reset: bool = False) -> bool:
    """Seed the database. Returns False if it already had data (and reset is off)."""
    if reset:
        clear_database()
    create_tables()

    with get_connection() as connection:
        if connection.execute("SELECT COUNT(*) FROM categories").fetchone()[0] > 0:
            return False

    category_ids = {}
    for name, budget in CATEGORIES:
        category_ids[name] = CategoryRepository().add(Category(name, budget)).id

    for name, amount, description, days_ago in EXPENSES:
        day = (date.today() - timedelta(days=days_ago)).isoformat()
        ExpenseRepository().add(Expense(category_ids[name], amount, description, day))

    print(f"Seeded {len(CATEGORIES)} categories and {len(EXPENSES)} expenses.")
    return True


if __name__ == "__main__":
    if not seed(reset="--reset" in sys.argv):
        print("Database already has data. Use --reset to wipe it and seed again.")
