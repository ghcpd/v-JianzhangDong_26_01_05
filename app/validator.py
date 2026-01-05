from dataclasses import dataclass
from datetime import datetime

@dataclass
class Item:
    id: int
    name: str
    created_at: datetime
