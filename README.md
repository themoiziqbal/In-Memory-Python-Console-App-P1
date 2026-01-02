# Phase I – Todo In-Memory Console Application

A Spec-Driven Development (SDD) Python console application for managing todo tasks with in-memory storage.

## Features

- **Full CRUD Operations**: Create, view, update, delete, and toggle task completion
- **Dual Mode Interface**: Interactive menu mode and command-line interface
- **Input Validation**: Comprehensive validation for task data
- **Error Handling**: Graceful error messages for invalid operations
- **In-Memory Storage**: Fast data access (note: data is lost on application exit)

## Installation

```bash
pip install -r requirements.txt
```

Or using uv (recommended):
```bash
uv sync
```

## Usage

### Interactive Mode

Run the application without arguments to enter interactive menu mode:

```bash
uv run src/main.py
# or
python src/main.py
```

**Menu Navigation Demo:**

```
=== Todo Console Menu ===
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit
=========================

Enter your choice (1-6): 1
Enter task title: Buy groceries
Enter description (optional): Milk, eggs, bread

Task #1 created: 'Buy groceries'

=== Todo Console Menu ===
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit
=========================

Enter your choice (1-6): 2

=== Your Tasks ===
ID | Title          | Status   | Description
---+----------------+----------+-------------------
 1 | Buy groceries  | [ ]      | Milk, eggs, bread
---+----------------+----------+-------------------
```

### CLI Mode

Execute commands directly from the command line:

```bash
# Add a task
uv run src/main.py add "Buy groceries"
uv run src/main.py add "Write code" "Feature X implementation"

# List all tasks
uv run src/main.py list

# Update a task
uv run src/main.py update 1 "Buy milk and eggs"

# Delete a task
uv run src/main.py delete 1

# Toggle task completion
uv run src/main.py toggle 2
```

## Testing

Run all tests:
```bash
pytest tests/
```

Run specific test files:
```bash
pytest tests/unit/test_task.py
pytest tests/integration/test_workflow.py
```

Run with coverage:
```bash
pytest tests/ --cov=src --cov-report=html
```

## Project Structure

```
TodoIn-MemoryPythonConsoleApp/
├── src/
│   ├── models/
│   │   └── task.py              # Task dataclass model
│   ├── services/
│   │   ├── storage.py           # In-memory storage manager
│   │   └── validator.py         # Input validation
│   ├── ui/
│   │   ├── console.py           # Console UI components
│   │   └── menu.py              # Interactive menu builder
│   ├── cli/
│   │   └── parser.py            # Command-line parser
│   └── main.py                  # Application entry point
├── tests/
│   ├── unit/                    # Unit tests
│   │   ├── test_task.py
│   │   ├── test_storage.py
│   │   ├── test_validator.py
│   │   └── test_parser.py
│   └── integration/             # Integration tests
│       └── test_workflow.py
├── specs/phase-i/               # SDD documentation
│   ├── spec.md
│   ├── plan.md
│   ├── data-model.md
│   ├── quickstart.md
│   └── tasks.md
└── README.md
```

## Architecture

### Layered Architecture

- **Models Layer** (`src/models/`): Domain entities
- **Services Layer** (`src/services/`): Business logic and data management
- **UI Layer** (`src/ui/`): User interface components
- **CLI Layer** (`src/cli/`): Command parsing and routing

### Key Components

- **Task**: Dataclass representing a todo item with ID, title, description, completion status, and timestamp
- **TodoStorageManager**: Singleton class managing in-memory task storage with auto-incrementing IDs
- **TaskValidator**: Validates task data before operations
- **MenuBuilder**: Builds and manages the interactive console menu
- **CommandParser**: Parses CLI commands into structured data
- **ConsoleUI**: Handles formatted output for tasks and messages

## Documentation

- [Specification](specs/phase-i/spec.md) – Feature requirements
- [Architecture Plan](specs/phase-i/plan.md) – Technical design decisions
- [Data Model](specs/phase-i/data-model.md) – Entity definitions
- [Implementation Tasks](specs/phase-i/tasks.md) – Task breakdown
- [Quick Start Guide](specs/phase-i/quickstart.md) – Usage examples

## License

MIT
