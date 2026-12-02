from dataclasses import dataclass
from datetime import date


@dataclass
class Expense:
    expense_id: int
    trip_id: int
    category: str
    amount: float
    expense_date: date
    description: str