from dataclasses import dataclass
from datetime import date


@dataclass
class Trip:
    trip_id: int
    destination: str
    start_date: date
    end_date: date
    transport: str
    category: str