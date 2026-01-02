"""Unit tests for TaskValidator."""

import pytest
from src.services.validator import TaskValidator


class TestTaskValidator:
    """Test TaskValidator functionality."""

    def test_validate_valid_title(self):
        """Test validating a valid title."""
        is_valid, error = TaskValidator.validate_title("Valid Title")
        assert is_valid is True
        assert error == ""

    def test_validate_empty_title(self):
        """Test validating an empty title."""
        is_valid, error = TaskValidator.validate_title("")
        assert is_valid is False
        assert "Title is required" in error

    def test_validate_whitespace_title(self):
        """Test validating a title with only whitespace."""
        is_valid, error = TaskValidator.validate_title("   ")
        assert is_valid is False
        assert "Title is required" in error

    def test_validate_non_string_title(self):
        """Test validating a non-string title."""
        is_valid, error = TaskValidator.validate_title(123)
        assert is_valid is False
        assert "Title is required" in error

    def test_validate_valid_description(self):
        """Test validating a valid description."""
        is_valid, error = TaskValidator.validate_description("Valid Description")
        assert is_valid is True
        assert error == ""

    def test_validate_empty_description(self):
        """Test validating an empty description."""
        is_valid, error = TaskValidator.validate_description("")
        assert is_valid is True
        assert error == ""

    def test_validate_non_string_description(self):
        """Test validating a non-string description."""
        is_valid, error = TaskValidator.validate_description(123)
        assert is_valid is False
        assert "Description must be a string" in error

    def test_validate_valid_id(self):
        """Test validating a valid ID."""
        is_valid, error = TaskValidator.validate_id(1)
        assert is_valid is True
        assert error == ""

    def test_validate_zero_id(self):
        """Test validating a zero ID."""
        is_valid, error = TaskValidator.validate_id(0)
        assert is_valid is False
        assert "Invalid task ID" in error

    def test_validate_negative_id(self):
        """Test validating a negative ID."""
        is_valid, error = TaskValidator.validate_id(-1)
        assert is_valid is False
        assert "Invalid task ID" in error

    def test_validate_non_integer_id(self):
        """Test validating a non-integer ID."""
        is_valid, error = TaskValidator.validate_id("abc")
        assert is_valid is False
        assert "Invalid task ID" in error

    def test_validate_float_id(self):
        """Test validating a float ID."""
        is_valid, error = TaskValidator.validate_id(1.5)
        assert is_valid is False
        assert "Invalid task ID" in error

    def test_validate_valid_completed(self):
        """Test validating a valid completed status."""
        is_valid, error = TaskValidator.validate_completed(True)
        assert is_valid is True
        assert error == ""

        is_valid, error = TaskValidator.validate_completed(False)
        assert is_valid is True
        assert error == ""

    def test_validate_non_boolean_completed(self):
        """Test validating a non-boolean completed status."""
        is_valid, error = TaskValidator.validate_completed("yes")
        assert is_valid is False
        assert "Completed status must be a boolean" in error

    def test_validate_integer_completed(self):
        """Test validating an integer as completed status."""
        is_valid, error = TaskValidator.validate_completed(1)
        assert is_valid is False
        assert "Completed status must be a boolean" in error
