from dataclasses import dataclass


@dataclass
class TravelCategory:
    category_id: int
    name: str
    description: str