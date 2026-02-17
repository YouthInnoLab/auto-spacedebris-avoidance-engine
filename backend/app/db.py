from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict

from app.schemas import TLEObject


@dataclass
class InMemoryDB:
    tles: Dict[str, TLEObject] = field(default_factory=dict)


db = InMemoryDB()
