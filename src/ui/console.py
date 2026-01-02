"""Console UI for Todo Application."""

from typing import List

from src.models.task import Task


class ConsoleUI:
    """Handles all console output and formatting."""

    @staticmethod
    def display_tasks(tasks: List[Task]) -> None:
        """Display tasks in a formatted table."""
        if not tasks:
            print("No tasks found.")
            return

        # Calculate column widths
        max_id = max(len(str(t.id)) for t in tasks) if tasks else 2
        max_title = max(len(t.title) for t in tasks) if tasks else 5
        max_desc = max(len(t.description[:20]) for t in tasks) if tasks else 9

        # Print header
        header = f"{'ID':<{max_id}} | {'Title':<{max_title}} | Status | Description"
        print(header)
        print("-" * len(header))

        # Print tasks
        for task in tasks:
            status = "[✓]" if task.completed else "[ ]"
            desc_preview = task.description[:20] + "..." if len(task.description) > 20 else task.description
            row = f"{task.id:<{max_id}} | {task.title:<{max_title}} | {status:6} | {desc_preview:<20}"
            print(row)

    @staticmethod
    def show_message(message: str, success: bool = True) -> None:
        """Display success or error message."""
        prefix = "Success:" if success else "Error:"
        print(f"{prefix} {message}")
