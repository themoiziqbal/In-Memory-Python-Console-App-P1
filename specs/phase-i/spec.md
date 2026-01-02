# Spec-Kit Plus Architecture
## Phase I – Todo In-Memory Console Application
### Spec-Driven Development with Reusable Intelligence

---

## 1. Project Constitution

### Core Principles
- Spec-Driven Development only
- No manual Python coding
- All behavior defined through specs, agents, and skills
- Claude Code is the sole implementation agent
- In-memory storage only (Phase I constraint)

### Delegated Intelligence Model

#### Main Agent
- **TodoCLIArchitect**
  - Orchestrates the entire system
  - Reads constitution, agents, skills, and feature specs
  - Coordinates sub-agents
  - Generates final implementation via Claude Code

#### Sub-Agents
- **TodoStorageManager**
- **TaskValidator**

#### Reusable Skills
- PythonTaskModelSkill
- ConsoleUISkill
- CommandParserSkill
- MenuBuilderSkill

### Delegation Rules
- Main Agent controls execution flow
- Sub-Agents handle specialized responsibilities
- Skills provide reusable intelligence patterns
- No component may bypass validation or specs
- Sub-Agents do not generate implementation code

---

## 2. Sub-Agents Definitions

---

### Sub-Agent: TodoStorageManager

**Role**
Handles all in-memory storage operations for Todo tasks.

**Responsibilities**
- Maintain an in-memory list of tasks
- Generate unique positive integer IDs
- Add new tasks
- Delete tasks by ID
- Update tasks by ID
- Toggle task completion (complete / incomplete)
- List all tasks

**Constraints**
- In-memory only
- No validation logic
- No UI or console rendering

**Usage**
Invoked by the Main Agent whenever task storage operations are required.
Assumes all incoming data has already been validated.

---

### Sub-Agent: TaskValidator

**Role**
Validates all task-related data before any operation.

**Responsibilities**
- Ensure title is non-empty
- Ensure description is a string if provided
- Ensure completed flag is boolean
- Ensure task ID is a positive integer
- Return clear, human-readable validation errors

**Validation Rules**
- Title: required, non-empty string
- Description: optional, string only
- Completed: boolean
- ID: positive integer

**Usage**
Must be invoked before:
- Adding a task
- Updating a task
- Toggling completion status

---

## 3. Reusable Skills Definitions

---

### Skill: PythonTaskModelSkill

**Role**
Defines the canonical Task data model.

**Fields**
- id: integer
- title: string (required)
- description: string (optional)
- completed: boolean (default false)
- created_at: datetime (default now)

**Behavioral Expectations**
- Task must be convertible to a dictionary
- Task must have a readable string representation

**Conceptual Methods**
- to_dict()
- __str__()

**Usage**
Used by:
- Main Agent
- TodoStorageManager
to ensure consistent task structure across the system.

---

### Skill: ConsoleUISkill

**Role**
Handles all console output and formatting.

**Features**
- Pretty table display for tasks
- Columns:
  - ID
  - Title
  - Status ([✓] or [ ])
  - Description preview
- Success messages
- Error messages

**UI Principles**
- Clean and readable output
- Consistent formatting
- Clear success and failure indicators

**Usage**
Invoked whenever data or feedback needs to be shown to the user.

---

### Skill: CommandParserSkill

**Role**
Parses raw user input into structured commands.

**Supported Commands**
- add <title> <description?>
- update <id> <new title>
- delete <id>
- toggle <id>
- list

**Example**
Input:
`add Buy milk tomorrow`

Parsed Intent:
- action: add
- title: Buy milk
- description: tomorrow

**Usage**
Used before validation and execution to interpret user intent.

---

### Skill: MenuBuilderSkill

**Role**
Builds and manages the main console menu loop.

**Menu Options**
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit

**Behavior**
- Display menu repeatedly
- Capture user selection
- Route action to the Main Agent

**Usage**
Acts as the primary user interaction loop for the console application.

---

## 4. Auto-Generated Slash Commands

The following slash commands are generated for Spec-Kit Plus