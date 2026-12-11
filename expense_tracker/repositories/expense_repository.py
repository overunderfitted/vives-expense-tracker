"""Database operations for expenses."""
from ..database import get_connection
from ..models import Expense


class ExpenseRepository:
    def add(self, expense: Expense) -> Expense:
        with get_connection() as connection:
            cursor = connection.execute(
                "INSERT INTO expenses (category_id, amount, description, date) VALUES (?, ?, ?, ?)",
                (expense.category_id, expense.amount, expense.description, expense.date),
            )
        expense.id = cursor.lastrowid
        return expense

    def get_by_id(self, expense_id: int) -> Expense | None:
        with get_connection() as connection:
            row = connection.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,)).fetchone()
        return Expense(**dict(row)) if row else None

    def get_all(self) -> list[Expense]:
        with get_connection() as connection:
            rows = connection.execute("SELECT * FROM expenses ORDER BY date DESC").fetchall()
        return [Expense(**dict(row)) for row in rows]

    def update(self, expense: Expense) -> None:
        with get_connection() as connection:
            connection.execute(
                "UPDATE expenses SET category_id = ?, amount = ?, description = ?, date = ? WHERE id = ?",
                (expense.category_id, expense.amount, expense.description, expense.date, expense.id),
            )

    def delete(self, expense_id: int) -> None:
        with get_connection() as connection:
            connection.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))

    def totals_per_category(self, month: str) -> list[dict]:
        """Amount spent per category in a month, e.g. month="2026-12"."""
        with get_connection() as connection:
            rows = connection.execute(
                """SELECT c.id, c.name, c.monthly_budget, COALESCE(SUM(e.amount), 0) AS spent
                   FROM categories c
                   LEFT JOIN expenses e ON e.category_id = c.id AND e.date LIKE ?
                   GROUP BY c.id
                   ORDER BY c.name""",
                (f"{month}-%",),
            ).fetchall()
        return [dict(row) for row in rows]
