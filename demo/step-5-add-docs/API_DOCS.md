# Task Tracker API

## Functions

### `create_task(title, priority="medium")`
Create a new task. Priority: `low`, `medium`, `high`.

### `list_tasks(status_filter=None)`
List all tasks. Optionally filter by status: `todo`, `in_progress`, `done`.

### `complete_task(task_id)`
Mark a task as done by ID.

## Example

```python
from api import create_task, list_tasks, complete_task

create_task("Review PR", "high")
create_task("Write tests", "medium")

complete_task("1")

list_tasks(status_filter="done")
# [{"id": "1", "task": "[x] Review PR (high)"}]
```
