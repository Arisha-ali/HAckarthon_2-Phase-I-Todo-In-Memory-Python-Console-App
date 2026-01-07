# src/models.py

from dataclasses import dataclass
from typing import Literal

Status = Literal["Pending", "Complete"]

@dataclass
class TodoItem:
    """Represents a single to-do item."""
    id: int
    description: str
    status: Status = "Pending"
