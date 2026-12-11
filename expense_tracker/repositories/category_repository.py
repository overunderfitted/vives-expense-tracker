"""Database operations for categories."""
from ..database import get_connection
from ..models import Category


class CategoryRepository:
    def add(self, category: Category) -> Category:
        with get_connection() as connection:
            cursor = connection.execute(
                "INSERT INTO categories (name, monthly_budget) VALUES (?, ?)",
                (category.name, category.monthly_budget),
            )
        category.id = cursor.lastrowid
        return category

    def get_all(self) -> list[Category]:
        with get_connection() as connection:
            rows = connection.execute("SELECT * FROM categories ORDER BY name").fetchall()
        return [Category(**dict(row)) for row in rows]
