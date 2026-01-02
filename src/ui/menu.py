"""Menu builder for interactive mode."""

from typing import Callable, Dict


class MenuBuilder:
    """Builds and manages the main console menu loop."""

    MENU_OPTIONS: Dict[int, tuple] = {
        1: ("Add Task", "add"),
        2: ("List Tasks", "list"),
        3: ("Update Task", "update"),
        4: ("Delete Task", "delete"),
        5: ("Toggle Complete", "toggle"),
        6: ("Exit", "exit"),
    }

    @staticmethod
    def display() -> None:
        """Display the menu options."""
        print("\n=== Todo Console Menu ===")
        for num, (label, _) in MenuBuilder.MENU_OPTIONS.items():
            print(f"{num}. {label}")
        print("=" * 25)

    @staticmethod
    def get_user_choice() -> int:
        """Capture user selection."""
        while True:
            try:
                choice = int(input("\nEnter your choice (1-6): "))
                if 1 <= choice <= 6:
                    return choice
                print("Invalid choice. Please enter a number between 1 and 6.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    @staticmethod
    def route_choice(
        choice: int,
        add_handler: Callable,
        list_handler: Callable,
        update_handler: Callable,
        delete_handler: Callable,
        toggle_handler: Callable,
    ) -> bool:
        """Route choice to appropriate action. Returns True if should exit."""
        if choice == 6:
            return True  # Exit

        _, action = MenuBuilder.MENU_OPTIONS[choice]

        if action == "add":
            title = input("Enter task title: ")
            description = input("Enter description (optional): ")
            add_handler(title, description)
        elif action == "list":
            list_handler()
        elif action == "update":
            task_id = int(input("Enter task ID: "))
            new_title = input("Enter new title: ")
            update_handler(task_id, new_title)
        elif action == "delete":
            task_id = int(input("Enter task ID: "))
            delete_handler(task_id)
        elif action == "toggle":
            task_id = int(input("Enter task ID: "))
            toggle_handler(task_id)

        return False
