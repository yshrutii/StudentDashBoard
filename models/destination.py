from dataclasses import dataclass


@dataclass(frozen=True)
class Destination:
    destination_id: int
    city: str
    country: str
    description: str