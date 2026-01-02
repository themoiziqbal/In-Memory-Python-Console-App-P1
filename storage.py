from typing import List, Optional
from task import Task

class TodoStorageManager:
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add(self, task: Task) -> None:
        task.id = self._next_id
        self._tasks.append(task)
        self._next_id += 1

    def delete(self, task_id: int) -> None:
        task = self.get(task_id)
        if task:
            self._tasks.remove(task)

    def get(self, task_id: int) -> Optional[Task]:
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update(self, task_id: int, **kwargs) -> None:
        task = self.get(task_id)
        if task:
            for key, value in kwargs.items():
                if hasattr(task, key):
                    setattr(task, key, value)

    def toggle(self, task_id: int) -> None:
        task = self.get(task_id)
        if task:
            task.completed = not task.completed

    def list(self) -> List[Task]:
        return self._tasks
