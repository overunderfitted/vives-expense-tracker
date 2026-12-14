"""Example data, added when the database is still empty.

Run from the project root:  python -m scripts.seed_database
"""
from expense_tracker.database import create_tables, get_connection

CATEGORIES = [("Groceries", 300), ("Transport", 100), ("Rent", 650), ("Eating out", 120)]

# (category number in the list above, amount, description, date)
EXPENSES = [
    (1, 45.20, "Weekly shopping", "2026-12-12"),
    (1, 12.75, "Bakery", "2026-12-09"),
    (2, 25.00, "Train ticket", "2026-12-11"),
    (3, 650.00, "Monthly rent", "2026-12-08"),
    (4, 18.50, "Pizza", "2026-12-10"),
]


def seed():
    create_tables()
    connection = get_connection()
    if connection.execute("SELECT COUNT(*) FROM categories").fetchone()[0] == 0:
        connection.executemany("INSERT INTO categories (name, monthly_budget) VALUES (?, ?)", CATEGORIES)
        connection.executemany(
            "INSERT INTO expenses (category_id, amount, description, date) VALUES (?, ?, ?, ?)", EXPENSES
        )
        connection.commit()
        print("Example data added.")
    connection.close()

if __name__ == "__main__":
    seed()
