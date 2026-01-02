# Research: Phase I – Todo In-Memory Console Application

## 1. Technical Stack Selection

### Decision: Python 3 + Standard Library
**Choice**: Python 3.11+ with standard library (`dataclasses`, `argparse`, `datetime`).

**Rationale**:
- The feature spec ("Phase I – Todo In-Memory Console Application") implies a Python-based console app given the "Python Console App" context from the project name.
- "No manual Python coding" constraint in Spec 1.2 suggests Python is the implementation language.
- Standard library is sufficient for all requirements (dataclasses for model, argparse/cmd for UI, list for storage).
- No external dependencies needed, aligning with "No manual coding" by keeping the scope minimal and agent-manageable.

**Alternatives considered**:
- **Rich/PyQt**: Rejected for adding dependencies and complexity not required for a simple console app.
- **Click/Typer**: Rejected to avoid extra dependencies; `argparse` is sufficient.

## 2. Implementation Patterns

### Pattern: Command-Line vs. Interactive Menu
**Context**: The spec mentions both `CommandParserSkill` (CLI args) and `MenuBuilderSkill` (Interactive Input).

**Decision**: Implement both patterns, controlled by how the app is invoked.
- **Interactive Mode**: Run `python main.py` -> shows menu loop.
- **CLI Mode**: Run `python main.py add "Task Title"` -> executes and exits.

**Rationale**: Provides best UX for different use cases (interactive power user vs. quick script usage).

## 3. Storage Implementation

### Decision: In-Memory List with Singleton
**Choice**: A module-level list in `storage.py` guarded by a class instance.

**Rationale**:
- Simplest implementation for "In-memory only".
- Meets all requirements (add, delete, update, toggle, list).
- Dataclass `Task` is easily serializable to dict for potential future persistence (JSON/File).

## 4. Code Structure

### File breakdown
- `task.py`: Contains `Task` dataclass.
- `storage.py`: Contains `TodoStorageManager` class (singleton).
- `validator.py`: Contains `TaskValidator` class.
- `ui.py`: Contains `ConsoleUI` class.
- `parser.py`: Contains `CommandParser` class (wraps `argparse`).
- `menu.py`: Contains `MenuBuilder` class.
- `main.py`: Entry point.

**Rationale**: Matches the "Sub-Agents" and "Skills" definitions in the spec for 1:1 mapping.
