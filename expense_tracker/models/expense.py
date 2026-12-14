"""Expense model."""


class Expense:
    def __init__(self, category_id, amount, description, date, id=None):
        self.id = id
        self.category_id = category_id
        self.amount = amount
        self.description = description
        self.date = date  # text in the form YYYY-MM-DD
