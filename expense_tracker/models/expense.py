"""Expense model."""
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Expense:
    category_id: int
    amount: float
    description: str = ""
    date: str = field(default_factory=lambda: date.today().isoformat())  # YYYY-MM-DD
    id: int | None = None

    def __post_init__(self):
        if self.amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        try:
            date.fromisoformat(self.date)
        except ValueError:
            raise ValueError("Date must use YYYY-MM-DD format.") from None
