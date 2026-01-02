"""Validator for task data."""

from typing import Tuple


class TaskValidator:
    """Validates task data before operations."""

    @staticmethod
    def validate_title(title: str) -> Tuple[bool, str]:
        """Validate task title."""
        if not title or not isinstance(title, str) or title.strip() == "":
            return False, "Title is required and must be non-empty."
        return True, ""

    @staticmethod
    def validate_description(description: str) -> Tuple[bool, str]:
        """Validate task description."""
        if description is not None and not isinstance(description, str):
            return False, "Description must be a string."
        return True, ""

    @staticmethod
    def validate_completed(completed: bool) -> Tuple[bool, str]:
        """Validate task completion status."""
        if not isinstance(completed, bool):
            return False, "Completed status must be a boolean."
        return True, ""

    @staticmethod
    def validate_id(task_id: int) -> Tuple[bool, str]:
        """Validate task ID."""
        if not isinstance(task_id, int) or task_id <= 0:
            return False, "Invalid task ID. Must be a positive integer."
        return True, ""

    @classmethod
    def validate_task_data(
        cls, title: str, description: str = "", completed: bool = False
    ) -> Tuple[bool, str]:
        """Validate all task data."""
        is_valid, error = cls.validate_title(title)
        if not is_valid:
            return False, error

        is_valid, error = cls.validate_description(description)
        if not is_valid:
            return False, error

        is_valid, error = cls.validate_completed(completed)
        if not is_valid:
            return False, error

        return True, ""
