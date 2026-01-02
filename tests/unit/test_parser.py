"""Unit tests for CommandParser."""

import pytest
from sys import stderr
from io import StringIO
from contextlib import redirect_stderr
from src.cli.parser import CommandParser


class TestCommandParser:
    """Test CommandParser functionality."""

    def setup_method(self):
        """Create parser instance for each test."""
        self.parser = CommandParser()

    def test_parse_add_command(self):
        """Test parsing add command."""
        result = self.parser.parse(["add", "Buy", "milk"])
        assert result["command"] == "add"
        assert result["title"] == "Buy"
        assert result["description"] == "milk"

    def test_parse_add_command_single_word_title(self):
        """Test parsing add command with single word title."""
        result = self.parser.parse(["add", "Buy"])
        assert result["command"] == "add"
        assert result["title"] == "Buy"
        assert result["description"] == ""

    def test_parse_list_command(self):
        """Test parsing list command."""
        result = self.parser.parse(["list"])
        assert result["command"] == "list"

    def test_parse_update_command(self):
        """Test parsing update command - note: title is single word only."""
        result = self.parser.parse(["update", "1", "New"])
        assert result["command"] == "update"
        assert result["id"] == 1
        assert result["title"] == "New"

    def test_parse_delete_command(self):
        """Test parsing delete command."""
        result = self.parser.parse(["delete", "5"])
        assert result["command"] == "delete"
        assert result["id"] == 5

    def test_parse_toggle_command(self):
        """Test parsing toggle command."""
        result = self.parser.parse(["toggle", "3"])
        assert result["command"] == "toggle"
        assert result["id"] == 3

    def test_parse_none_args(self):
        """Test parsing None arguments."""
        result = self.parser.parse(None)
        assert result["command"] is None

    def test_parse_empty_list(self):
        """Test parsing empty list."""
        result = self.parser.parse([])
        assert result["command"] is None

    def test_parse_invalid_id_raises_error(self):
        """Test parsing command with invalid ID - argparse raises SystemExit."""
        # Argparse raises SystemExit with exit code 2 on error
        with pytest.raises(SystemExit):
            self.parser.parse(["delete", "abc"])

    def test_parse_update_without_id_raises_error(self):
        """Test parsing update command without ID - argparse raises SystemExit."""
        # Argparse raises SystemExit with exit code 2 on error
        with pytest.raises(SystemExit):
            self.parser.parse(["update", "New"])

    def test_parse_add_input(self):
        """Test parsing add input from interactive mode."""
        result = self.parser.parse_add_input("Buy milk")
        assert result["action"] == "add"
        assert result["title"] == "Buy"
        assert result["description"] == "milk"

    def test_parse_add_input_single_word(self):
        """Test parsing add input with single word."""
        result = self.parser.parse_add_input("Buy")
        assert result["action"] == "add"
        assert result["title"] == "Buy"
        assert result["description"] == ""

    def test_parse_add_input_empty(self):
        """Test parsing empty add input."""
        result = self.parser.parse_add_input("")
        assert result["action"] == "add"
        assert result["title"] == ""
        assert result["description"] == ""
