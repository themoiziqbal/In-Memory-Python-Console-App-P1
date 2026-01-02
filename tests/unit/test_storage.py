"""Unit tests for TodoStorageManager."""

import pytest
from src.models.task import Task
from src.services.storage import TodoStorageManager


class TestTodoStorageManager:
    """Test TodoStorageManager functionality."""

    def setup_method(self):
        """Reset storage before each test."""
        TodoStorageManager._instance = None
        TodoStorageManager._tasks = []

    def test_singleton_pattern(self):
        """Test that storage manager returns same instance."""
        storage1 = TodoStorageManager()
        storage2 = TodoStorageManager()
        assert storage1 is storage2

    def test_add_task(self):
        """Test adding a task to storage."""
        storage = TodoStorageManager()
        task = Task(id=1, title="Test Task")
        storage.add(task)

        tasks = storage.list()
        assert len(tasks) == 1
        assert tasks[0].id == 1
        assert tasks[0].title == "Test Task"

    def test_list_empty(self):
        """Test listing tasks when empty."""
        storage = TodoStorageManager()
        tasks = storage.list()
        assert tasks == []

    def test_list_multiple_tasks(self):
        """Test listing multiple tasks."""
        storage = TodoStorageManager()
        storage.add(Task(id=1, title="Task 1"))
        storage.add(Task(id=2, title="Task 2"))
        storage.add(Task(id=3, title="Task 3"))

        tasks = storage.list()
        assert len(tasks) == 3
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"
        assert tasks[2].title == "Task 3"

    def test_get_task(self):
        """Test getting a specific task by ID."""
        storage = TodoStorageManager()
        task = Task(id=1, title="Find Me")
        storage.add(task)

        result = storage.get(1)
        assert result is not None
        assert result.title == "Find Me"

    def test_get_nonexistent_task(self):
        """Test getting a task that doesn't exist."""
        storage = TodoStorageManager()
        result = storage.get(999)
        assert result is None

    def test_update_task(self):
        """Test updating an existing task."""
        storage = TodoStorageManager()
        storage.add(Task(id=1, title="Original"))

        storage.update(1, title="Updated")

        task = storage.get(1)
        assert task.title == "Updated"

    def test_update_nonexistent_task(self):
        """Test updating a task that doesn't exist."""
        storage = TodoStorageManager()
        storage.update(999, title="Nope")
        # Just verify no error thrown - implementation silently ignores non-existent
        assert storage.get(999) is None

    def test_delete_task(self):
        """Test deleting a task."""
        storage = TodoStorageManager()
        storage.add(Task(id=1, title="Delete Me"))

        storage.delete(1)
        assert storage.get(1) is None
        tasks = storage.list()
        assert len(tasks) == 0

    def test_delete_nonexistent_task(self):
        """Test deleting a task that doesn't exist."""
        storage = TodoStorageManager()
        storage.add(Task(id=1, title="Keep"))
        storage.delete(999)
        # Verify original task still exists
        tasks = storage.list()
        assert len(tasks) == 1
        assert tasks[0].id == 1

    def test_toggle_task(self):
        """Test toggling task completion status."""
        storage = TodoStorageManager()
        storage.add(Task(id=1, title="Toggle Me", completed=False))

        storage.toggle(1)
        task = storage.get(1)
        assert task.completed is True

    def test_toggle_nonexistent_task(self):
        """Test toggling a task that doesn't exist."""
        storage = TodoStorageManager()
        storage.toggle(999)
        # Just verify no error thrown - implementation silently ignores non-existent

    def test_get_next_id(self):
        """Test auto-incrementing ID generation."""
        storage = TodoStorageManager()
        assert storage.get_next_id() == 1
        storage.add(Task(id=1, title="Task 1"))
        assert storage.get_next_id() == 2
        storage.add(Task(id=2, title="Task 2"))
        assert storage.get_next_id() == 3
