"""Reading and saving expenses in the database."""
from ..database import get_connection
from ..models import Expense


class ExpenseRepository:
    def add(self, expense):
        connection = get_connection()
        connection.execute(
            "INSERT INTO expenses (category_id, amount, description, date) VALUES (?, ?, ?, ?)",
            (expense.category_id, expense.amount, expense.description, expense.date),
        )
        connection.commit()
        connection.close()

    def get_all(self):
        connection = get_connection()
        rows = connection.execute(
            "SELECT id, category_id, amount, description, date FROM expenses ORDER BY date DESC"
        ).fetchall()
        connection.close()
        expenses = []
        for id, category_id, amount, description, date in rows:
            expenses.append(Expense(category_id, amount, description, date, id))
        return expenses
