"""In-memory storage manager for Todo tasks."""

from typing import List, Optional

from src.models.task import Task


class TodoStorageManager:
    """Manages in-memory storage of todo tasks."""

    _instance: Optional["TodoStorageManager"] = None

    def __new__(cls) -> "TodoStorageManager":
        """Singleton pattern."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._tasks: List[Task] = []
            cls._instance._next_id = 1
        return cls._instance

    def add(self, task: Task) -> None:
        """Add a new task to storage."""
        self._tasks.append(task)

    def delete(self, task_id: int) -> None:
        """Delete a task by ID."""
        self._tasks = [t for t in self._tasks if t.id != task_id]

    def update(self, task_id: int, **kwargs) -> None:
        """Update a task by ID."""
        for task in self._tasks:
            if task.id == task_id:
                for key, value in kwargs.items():
                    if hasattr(task, key):
                        setattr(task, key, value)
                break

    def toggle(self, task_id: int) -> None:
        """Toggle task completion status."""
        for task in self._tasks:
            if task.id == task_id:
                task.completed = not task.completed
                break

    def list(self) -> List[Task]:
        """Return all tasks."""
        return self._tasks.copy()

    def get_next_id(self) -> int:
        """Get the next unique task ID."""
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def get(self, task_id: int) -> Optional[Task]:
        """Get a task by ID."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None
