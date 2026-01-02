# Data Model: Phase I – Todo In-Memory Console Application

## 1. Entities

### 1.1 Task

**Description**: Represents a single todo item.

| Field | Type | Required | Default | Validation/Constraints |
|-------|------|----------|---------|------------------------|
| `id` | Integer | Yes | Auto-generated | > 0, Unique |
| `title` | String | Yes | N/A | Non-empty string |
| `description` | String | No | `""` | String |
| `completed` | Boolean | No | `False` | Boolean |
| `created_at` | DateTime | No | `datetime.now()` | Valid datetime |

**Relationships**:
- None (Top-level entity in this phase).

## 2. Validation Rules

### 2.1 TaskValidator Rules

| Field | Rule | Error Message (Example) |
|-------|------|------------------------|
| `title` | Must be present and non-empty. | "Title is required." |
| `description` | If provided, must be a string. | "Description must be a string." |
| `completed` | Must be a boolean. | "Completed status must be a boolean." |
| `id` | Must be a positive integer. | "Invalid task ID." |

## 3. State Transitions

### 3.1 Task Lifecycle

```text
Created -> (Update Title/Desc) -> Active
       -> (Toggle) -> Completed
       -> (Delete) -> Deleted
```

**Note**: No "Archiving" or "Recurring" features in Phase I.
