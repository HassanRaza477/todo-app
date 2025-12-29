from dataclasses import dataclass, field
from typing import List

@dataclass
class Task:
    """Represents a single to-do item."""
    id: int
    title: str
    description: str
    completed: bool = False
