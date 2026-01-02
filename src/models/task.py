"""Task data model for the Todo Console Application."""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Task:
    """Represents a single todo item."""

    id: int
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)

    def to_dict(self) -> dict:
        """Convert task to dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat(),
        }

    def __str__(self) -> str:
        """Return a readable string representation."""
        status = "[✓]" if self.completed else "[ ]"
        return f"{self.id} {status} {self.title}" + (
            f" - {self.description}" if self.description else ""
        )
