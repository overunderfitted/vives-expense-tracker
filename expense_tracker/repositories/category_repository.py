"""Reading and saving categories in the database."""
from ..database import get_connection
from ..models import Category


class CategoryRepository:
    def get_all(self):
        connection = get_connection()
        rows = connection.execute("SELECT id, name, monthly_budget FROM categories ORDER BY name").fetchall()
        connection.close()
        categories = []
        for id, name, monthly_budget in rows:
            categories.append(Category(name, monthly_budget, id))
        return categories

    def get_names(self):
        """Return a dictionary: category id -> category name."""
        names = {}
        for category in self.get_all():
            names[category.id] = category.name
        return names
