"""Unit tests for Task model."""

import pytest
from datetime import datetime
from src.models.task import Task


class TestTask:
    """Test Task dataclass functionality."""

    def test_task_creation_with_defaults(self):
        """Test creating a task with default values."""
        task = Task(id=1, title="Test Task")
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.completed is False
        assert isinstance(task.created_at, datetime)

    def test_task_creation_with_all_fields(self):
        """Test creating a task with all fields specified."""
        now = datetime.now()
        task = Task(id=2, title="Full Task", description="Description", completed=True, created_at=now)
        assert task.id == 2
        assert task.title == "Full Task"
        assert task.description == "Description"
        assert task.completed is True
        assert task.created_at == now

    def test_to_dict(self):
        """Test converting task to dictionary."""
        task = Task(id=3, title="Dict Task", description="Test")
        result = task.to_dict()
        assert result["id"] == 3
        assert result["title"] == "Dict Task"
        assert result["description"] == "Test"
        assert result["completed"] is False
        assert "created_at" in result

    def test_str_representation(self):
        """Test string representation of task."""
        task = Task(id=4, title="String Task", completed=False)
        result = str(task)
        assert "4" in result
        assert "String Task" in result
        assert "[ ]" in result

    def test_str_completed(self):
        """Test string representation of completed task."""
        task = Task(id=5, title="Done Task", completed=True)
        result = str(task)
        assert "5" in result
        assert "[✓]" in result
        assert "Done Task" in result

    def test_str_with_description(self):
        """Test string representation with description."""
        task = Task(id=6, title="Task with Desc", description="This is a description", completed=False)
        result = str(task)
        assert "6" in result
        assert "Task with Desc" in result
        assert "This is a description" in result
