"""Entry point for Todo Console Application."""

import sys
from src.cli.parser import CommandParser
from src.services.storage import TodoStorageManager
from src.services.validator import TaskValidator
from src.models.task import Task
from src.ui.console import ConsoleUI
from src.ui.menu import MenuBuilder


def handle_add(title: str, description: str = "") -> None:
    """Handle Add Task command."""
    try:
        # Validate
        is_valid, error = TaskValidator.validate_title(title)
        if not is_valid:
            ConsoleUI.show_message(error, success=False)
            return

        is_valid, error = TaskValidator.validate_description(description)
        if not is_valid:
            ConsoleUI.show_message(error, success=False)
            return

        # Create task
        storage = TodoStorageManager()
        task_id = storage.get_next_id()
        task = Task(id=task_id, title=title, description=description)
        storage.add(task)

        ConsoleUI.show_message(f"Task #{task_id} created: '{title}'", success=True)
    except Exception as e:
        ConsoleUI.show_message(f"Error adding task: {e}", success=False)


def handle_list() -> None:
    """Handle List Tasks command."""
    try:
        storage = TodoStorageManager()
        tasks = storage.list()
        ConsoleUI.display_tasks(tasks)
    except Exception as e:
        ConsoleUI.show_message(f"Error listing tasks: {e}", success=False)


def handle_update(task_id: int, new_title: str) -> None:
    """Handle Update Task command."""
    try:
        # Validate ID
        is_valid, error = TaskValidator.validate_id(task_id)
        if not is_valid:
            ConsoleUI.show_message(error, success=False)
            return

        # Validate title
        is_valid, error = TaskValidator.validate_title(new_title)
        if not is_valid:
            ConsoleUI.show_message(error, success=False)
            return

        # Update task
        storage = TodoStorageManager()
        if storage.get(task_id) is None:
            ConsoleUI.show_message(f"Task #{task_id} not found.", success=False)
            return

        storage.update(task_id, title=new_title)
        ConsoleUI.show_message(f"Task #{task_id} updated.", success=True)
    except Exception as e:
        ConsoleUI.show_message(f"Error updating task: {e}", success=False)


def handle_delete(task_id: int) -> None:
    """Handle Delete Task command."""
    try:
        # Validate ID
        is_valid, error = TaskValidator.validate_id(task_id)
        if not is_valid:
            ConsoleUI.show_message(error, success=False)
            return

        # Delete task
        storage = TodoStorageManager()
        if storage.get(task_id) is None:
            ConsoleUI.show_message(f"Task #{task_id} not found.", success=False)
            return

        storage.delete(task_id)
        ConsoleUI.show_message(f"Task #{task_id} deleted.", success=True)
    except Exception as e:
        ConsoleUI.show_message(f"Error deleting task: {e}", success=False)


def handle_toggle(task_id: int) -> None:
    """Handle Toggle Task command."""
    try:
        # Validate ID
        is_valid, error = TaskValidator.validate_id(task_id)
        if not is_valid:
            ConsoleUI.show_message(error, success=False)
            return

        # Toggle task
        storage = TodoStorageManager()
        task = storage.get(task_id)
        if task is None:
            ConsoleUI.show_message(f"Task #{task_id} not found.", success=False)
            return

        storage.toggle(task_id)
        status = "completed" if task.completed else "incomplete"
        ConsoleUI.show_message(f"Task #{task_id} marked as {status}.", success=True)
    except Exception as e:
        ConsoleUI.show_message(f"Error toggling task: {e}", success=False)


def main():
    """Main entry point."""
    parser = CommandParser()

    # Check if CLI args provided
    if len(sys.argv) > 1:
        try:
            args = parser.parse(sys.argv[1:])
            command = args.get("command")

            if command == "add":
                handle_add(args["title"], args["description"])
            elif command == "list":
                handle_list()
            elif command == "update":
                handle_update(args["id"], args["title"])
            elif command == "delete":
                handle_delete(args["id"])
            elif command == "toggle":
                handle_toggle(args["id"])
            else:
                print("Unknown command.")
        except Exception as e:
            ConsoleUI.show_message(f"Command error: {e}", success=False)
    else:
        # Interactive mode
        try:
            while True:
                MenuBuilder.display()
                choice = MenuBuilder.get_user_choice()
                should_exit = MenuBuilder.route_choice(
                    choice,
                    handle_add,
                    handle_list,
                    handle_update,
                    handle_delete,
                    handle_toggle,
                )
                if should_exit:
                    print("Goodbye!")
                    break
        except KeyboardInterrupt:
            print("\n\nExiting...")
        except Exception as e:
            ConsoleUI.show_message(f"Unexpected error: {e}", success=False)


if __name__ == "__main__":
    main()
