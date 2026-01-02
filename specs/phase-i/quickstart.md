# Quickstart: Phase I – Todo In-Memory Console Application

## Prerequisites
- Python 3.11 or higher.

## Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd TodoIn-MemoryPythonConsoleApp
   ```

## Usage

### Interactive Mode
Run without arguments to enter the menu loop:
```bash
python main.py
```

### CLI Mode
Run with commands to perform actions directly:
```bash
# Add a task
python main.py add "Buy groceries"

# List tasks
python main.py list

# Toggle completion
python main.py toggle 1

# Delete a task
python main.py delete 1
```

## Development

### Running Tests
```bash
pytest tests/
```

### Project Structure
- `src/task.py`: Task data model.
- `src/storage.py`: In-memory storage.
- `src/validator.py`: Input validation.
- `src/ui.py`: Console output.
- `src/parser.py`: Command parsing.
- `src/menu.py`: Interactive menu.
- `main.py`: Entry point.
