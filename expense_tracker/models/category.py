"""Category model."""


class Category:
    def __init__(self, name, monthly_budget=0, id=None):
        self.id = id
        self.name = name
        self.monthly_budget = monthly_budget
