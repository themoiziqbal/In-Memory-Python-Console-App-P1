"""Command parser for CLI arguments."""

from argparse import ArgumentParser
from typing import Optional, Dict, Any


class CommandParser:
    """Parses raw user input into structured commands."""

    def __init__(self):
        """Initialize the parser."""
        self._parser = ArgumentParser(description="Todo Console Application")
        self._setup_commands()

    def _setup_commands(self):
        """Setup CLI commands."""
        subparsers = self._parser.add_subparsers(dest="command", help="Available commands")

        # Add command
        add_parser = subparsers.add_parser("add", help="Add a new task")
        add_parser.add_argument("title", help="Task title")
        add_parser.add_argument("description", nargs="?", default="", help="Task description")

        # List command
        subparsers.add_parser("list", help="List all tasks")

        # Update command
        update_parser = subparsers.add_parser("update", help="Update a task")
        update_parser.add_argument("id", type=int, help="Task ID")
        update_parser.add_argument("title", help="New task title")

        # Delete command
        delete_parser = subparsers.add_parser("delete", help="Delete a task")
        delete_parser.add_argument("id", type=int, help="Task ID")

        # Toggle command
        toggle_parser = subparsers.add_parser("toggle", help="Toggle task completion")
        toggle_parser.add_argument("id", type=int, help="Task ID")

    def parse(self, args: Optional[list] = None) -> Dict[str, Any]:
        """Parse CLI arguments."""
        if args is None:
            return {"command": None}
        parsed = self._parser.parse_args(args)
        return vars(parsed)

    def parse_add_input(self, input_str: str) -> Dict[str, Any]:
        """Parse add command from interactive input."""
        parts = input_str.split(maxsplit=1)
        if not parts or len(parts) < 1:
            return {"action": "add", "title": "", "description": ""}
        title = parts[0]
        description = parts[1] if len(parts) > 1 else ""
        return {"action": "add", "title": title, "description": description}
