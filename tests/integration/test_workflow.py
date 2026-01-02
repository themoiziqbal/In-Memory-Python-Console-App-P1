"""Integration tests for end-to-end workflow."""

import pytest
from src.models.task import Task
from src.services.storage import TodoStorageManager
from src.services.validator import TaskValidator
from src.cli.parser import CommandParser


class TestWorkflow:
    """Test end-to-end workflow."""

    def setup_method(self):
        """Reset storage before each test."""
        TodoStorageManager._instance = None
        TodoStorageManager._tasks = []

    def test_add_list_update_toggle_delete_workflow(self):
        """Test complete CRUD workflow: add -> list -> update -> toggle -> delete."""
        storage = TodoStorageManager()

        # Step 1: Add tasks
        task1 = Task(id=storage.get_next_id(), title="Buy groceries")
        storage.add(task1)

        task2 = Task(id=storage.get_next_id(), title="Write code", description="Feature X")
        storage.add(task2)

        # Verify tasks added
        tasks = storage.list()
        assert len(tasks) == 2
        assert tasks[0].title == "Buy groceries"
        assert tasks[1].title == "Write code"

        # Step 2: Update a task
        storage.update(task1.id, title="Buy milk and eggs")
        updated_task = storage.get(task1.id)
        assert updated_task.title == "Buy milk and eggs"

        # Step 3: Toggle task completion
        storage.toggle(task2.id)
        toggled_task = storage.get(task2.id)
        assert toggled_task.completed is True

        # Step 4: List again to verify changes
        tasks = storage.list()
        assert len(tasks) == 2
        assert tasks[0].title == "Buy milk and eggs"
        assert tasks[1].completed is True

        # Step 5: Delete a task
        storage.delete(task1.id)
        tasks = storage.list()
        assert len(tasks) == 1
        assert tasks[0].id == task2.id

    def test_parser_to_storage_integration(self):
        """Test parsing commands and executing storage operations."""
        parser = CommandParser()
        storage = TodoStorageManager()

        # Add task via parser
        args = parser.parse(["add", "Test", "Task"])
        assert args["command"] == "add"

        # Validate and create
        is_valid, _ = TaskValidator.validate_title(args["title"])
        assert is_valid

        is_valid, _ = TaskValidator.validate_description(args["description"])
        assert is_valid

        task = Task(id=storage.get_next_id(), title=args["title"], description=args["description"])
        storage.add(task)

        # Verify
        tasks = storage.list()
        assert len(tasks) == 1
        assert tasks[0].title == "Test"
        assert tasks[0].description == "Task"

    def test_validation_blocks_invalid_operations(self):
        """Test that validation prevents invalid operations."""
        storage = TodoStorageManager()

        # Try to add task with empty title
        is_valid, error = TaskValidator.validate_title("")
        assert not is_valid
        assert error is not None

        # Verify no task was added
        tasks = storage.list()
        assert len(tasks) == 0

    def test_multiple_task_management(self):
        """Test managing multiple tasks simultaneously."""
        storage = TodoStorageManager()

        # Add multiple tasks
        for i in range(5):
            task = Task(id=storage.get_next_id(), title=f"Task {i+1}")
            storage.add(task)

        # Verify all tasks added
        tasks = storage.list()
        assert len(tasks) == 5

        # Toggle every other task
        for i, task in enumerate(tasks):
            if i % 2 == 0:
                storage.toggle(task.id)

        # Verify toggle
        tasks = storage.list()
        completed_count = sum(1 for t in tasks if t.completed)
        assert completed_count == 3  # Tasks 1, 3, 5

        # Delete completed tasks
        for task in tasks[:]:
            if task.completed:
                storage.delete(task.id)

        # Verify deletion
        tasks = storage.list()
        assert len(tasks) == 2
        assert all(not t.completed for t in tasks)

    def test_id_uniqueness(self):
        """Test that all task IDs remain unique."""
        storage = TodoStorageManager()
        ids = set()

        # Add 10 tasks
        for i in range(10):
            task_id = storage.get_next_id()
            assert task_id not in ids, f"Duplicate ID found: {task_id}"
            ids.add(task_id)
            storage.add(Task(id=task_id, title=f"Task {i+1}"))

        # Verify all unique
        tasks = storage.list()
        task_ids = [t.id for t in tasks]
        assert len(task_ids) == len(set(task_ids))

    def test_error_recovery(self):
        """Test that system recovers from errors gracefully."""
        storage = TodoStorageManager()

        # Add a valid task
        task = Task(id=storage.get_next_id(), title="Valid Task")
        storage.add(task)

        # Try invalid operations
        assert storage.get(999) is None
        assert not storage.update(999, title="Nope")
        assert not storage.delete(999)
        assert not storage.toggle(999)

        # Verify valid task still exists
        tasks = storage.list()
        assert len(tasks) == 1
        assert tasks[0].title == "Valid Task"
