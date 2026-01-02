# Implementation Tasks: Phase I – Todo In-Memory Console Application

**Feature**: Phase I – Todo In-Memory Console Application
**Spec**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md) | **Data Model**: [data-model.md](data-model.md)

## Overview

This document contains all implementation tasks organized by user story, enabling independent implementation and testing. Each task follows a strict checklist format for clear execution.

---

## Phase 1: Setup

**Goal**: Initialize project structure and configuration.

- [X] T001 Create project directory structure per plan.md
  - Create `src/models/`, `src/services/`, `src/ui/`, `src/cli/`, `tests/unit/`, `tests/integration/`

- [X] T002 Initialize Python project with requirements.txt and setup.py
  - Add `pytest` to requirements.txt
  - Create minimal `setup.py` with metadata

- [X] T003 Create configuration files (.gitignore, README.md)
  - Configure .gitignore for Python (`.venv/`, `__pycache__/`, etc.)
  - Update README.md with project description and quickstart link

---

## Phase 2: Foundational

**Goal**: Implement shared infrastructure and core models used across all user stories.

### Core Model

- [X] T004 [P] Create Task dataclass in src/models/task.py
  - Fields: `id` (int), `title` (str), `description` (str, default `""`), `completed` (bool, default `False`), `created_at` (datetime, default `now`)
  - Implement `to_dict()` method
  - Implement `__str__()` method

### Storage Layer

- [X] T005 Create TodoStorageManager in src/services/storage.py
  - In-memory list with singleton pattern
  - Methods: `add()`, `delete()`, `update()`, `toggle()`, `list()`
  - Auto-generate unique positive integer IDs

### Validation Layer

- [X] T006 Create TaskValidator in src/services/validator.py
  - Validate task data before operations
  - Rules: title non-empty, description string, completed boolean, ID positive integer
  - Return clear human-readable error messages

---

## Phase 3: User Story 1 (Add Task)

**Goal**: User can create a new task with title and optional description.

**Independent Test Criteria**:
- User enters title and optional description
- Task is created with unique ID
- Validation errors display if title is missing

**Implementation Tasks**:

- [X] T007 [P] [US1] Implement add command handler in src/cli/parser.py
  - Parse `add <title> <description?>` syntax
  - Extract title and description separately

- [X] T008 [US1] Integrate Add Task in main.py
  - Wire parser → validator → storage → UI
  - Display success message with task ID

---

## Phase 4: User Story 2 (List Tasks)

**Goal**: User can view all tasks in a formatted table.

**Independent Test Criteria**:
- Table displays all tasks with ID, title, status, description preview
- Status shows `[✓]` for completed, `[ ]` for incomplete

**Implementation Tasks**:

- [X] T009 [P] [US2] Implement ConsoleUI in src/ui/console.py
  - Table display with columns: ID, Title, Status, Description
  - Success and error message formatting

- [X] T010 [US2] Integrate List Tasks in main.py
  - Route to storage.list() and console.display_tasks()

---

## Phase 5: User Story 3 (Update Task)

**Goal**: User can modify an existing task's title.

**Independent Test Criteria**:
- User provides valid task ID and new title
- Task title is updated
- Error displays if ID not found

**Implementation Tasks**:

- [X] T011 [P] [US3] Implement update command handler in src/cli/parser.py
  - Parse `update <id> <new title>` syntax

- [X] T012 [US3] Integrate Update Task in main.py
  - Wire parser → validator → storage → UI

---

## Phase 6: User Story 4 (Delete Task)

**Goal**: User can remove a task by ID.

**Independent Test Criteria**:
- User provides valid task ID
- Task is removed from storage
- Error displays if ID not found

**Implementation Tasks**:

- [X] T013 [P] [US4] Implement delete command handler in src/cli/parser.py
  - Parse `delete <id>` syntax

- [X] T014 [US4] Integrate Delete Task in main.py
  - Wire parser → validator → storage → UI

---

## Phase 7: User Story 5 (Toggle Complete)

**Goal**: User can mark a task as complete/incomplete.

**Independent Test Criteria**:
- User provides valid task ID
- Task completion status toggles
- Error displays if ID not found

**Implementation Tasks**:

- [X] T015 [P] [US5] Implement toggle command handler in src/cli/parser.py
  - Parse `toggle <id>` syntax

- [X] T016 [US5] Integrate Toggle Complete in main.py
  - Wire parser → validator → storage → UI

---

## Phase 8: User Story 6 (Interactive Menu)

**Goal**: User can interact with the app via a menu loop.

**Independent Test Criteria**:
- Menu displays options 1-6 repeatedly
- User selection routes to appropriate action
- Exit option terminates the loop

**Implementation Tasks**:

- [X] T017 [P] [US6] Implement MenuBuilder in src/ui/menu.py
  - Display menu options: 1. Add Task, 2. List Tasks, 3. Update Task, 4. Delete Task, 5. Toggle Complete, 6. Exit
  - Capture user selection and route to Main Agent

- [X] T018 [US6] Integrate Menu Loop in main.py
  - Default to interactive mode when no CLI args provided
  - Loop until Exit selected

---

## Phase 9: Polish & Cross-Cutting Concerns

**Goal**: Finalize application with error handling, testing, and documentation.

- [X] T019 Add comprehensive error handling in main.py
  - Catch and display validation errors gracefully
  - Handle invalid menu selections

- [X] T020 Write unit tests in tests/unit/
  - test_task.py: Task model tests
  - test_storage.py: Storage operations tests
  - test_validator.py: Validation rule tests
  - test_parser.py: Command parsing tests

- [X] T021 Write integration test in tests/integration/test_workflow.py
  - Test end-to-end workflow: add → list → update → toggle → delete

- [X] T022 Update README.md with usage instructions
  - Link to specs/phase-i/quickstart.md
  - Include installation and running instructions

---

## Dependencies

```text
Phase 1 (Setup) → Phase 2 (Foundational)
                           ↓
                           ↓
        ┌─────────────────────┼─────────────────────┐
        ↓                   ↓                     ↓
    Phase 3 (Add)    Phase 4 (List)   Phase 5 (Update)
        ↓                   ↓                     ↓
    Phase 6 (Delete) ← Phase 7 (Toggle) ← Phase 8 (Menu)
        ↓                   ↓
    Phase 9 (Polish) ←───────────────────────────┘
```

**User Story Independence**:
- Stories 1-5 (Add, List, Update, Delete, Toggle) can be implemented in parallel after Phase 2
- Story 6 (Menu) depends on Stories 1-5 for routing
- Phase 9 (Polish) depends on all user stories

---

## Parallel Execution Examples

### After Phase 2, Stories 1-5 can run in parallel:

```bash
# Terminal 1: Implement Add Task
- T007 [P] [US1] Implement add command handler in src/cli/parser.py
- T008 [US1] Integrate Add Task in main.py

# Terminal 2: Implement List Tasks
- T009 [P] [US2] Implement ConsoleUI in src/ui/console.py
- T010 [US2] Integrate List Tasks in main.py

# Terminal 3: Implement Update Task
- T011 [P] [US3] Implement update command handler in src/cli/parser.py
- T012 [US3] Integrate Update Task in main.py
```

### Parallel test execution:

```bash
# All unit tests can run in parallel
- T020 test_task.py
- T020 test_storage.py
- T020 test_validator.py
- T020 test_parser.py
```

---

## Implementation Strategy

### MVP Scope

**Minimum Viable Product** = Phase 1 + Phase 2 + Phase 3 (Add Task) + Phase 4 (List Tasks)

Delivers:
- Project structure
- Core model, storage, and validation
- Basic task creation and listing
- Can demo user value immediately

### Incremental Delivery

- **Sprint 1**: MVP (Phases 1-4) – Create and view tasks
- **Sprint 2**: Update/Delete/Toggle (Phases 5-7) – Full CRUD
- **Sprint 3**: Menu & Polish (Phases 8-9) – Interactive experience

### Testing Strategy

- Unit tests for all components (Phase 9)
- Integration test for end-to-end workflow (Phase 9)
- Each User Story includes manual test criteria for immediate verification

---

## Task Summary

| Metric | Count |
|---------|--------|
| Total Tasks | 22 |
| Setup Tasks | 3 |
| Foundational Tasks | 3 |
| User Story Tasks (US1-US6) | 12 |
| Polish Tasks | 4 |
| Parallelizable Tasks ([P]) | 10 |

**Format Validation**: All tasks follow the checklist format: `- [ ] [TaskID] [P?] [Story?] Description with file path`
