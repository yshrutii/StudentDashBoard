from dataclasses import dataclass


@dataclass
class Transport:
    transport_id: int
    mode: str
    provider: str
    cost: float