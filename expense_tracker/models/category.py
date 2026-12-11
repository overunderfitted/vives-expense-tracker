"""Category model."""
from dataclasses import dataclass


@dataclass
class Category:
    name: str
    monthly_budget: float = 0
    id: int | None = None

    def remaining(self, spent: float) -> float:
        return self.monthly_budget - spent
