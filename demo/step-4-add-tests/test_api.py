"""
Tests for the Task Tracker API.
This is PR #3 in our stack - depends on both models and api.
"""

from models import Priority, Status
from api import create_task, list_tasks, complete_task, TASKS


def setup():
    """Reset state before each test."""
    TASKS.clear()


def test_create_task():
    setup()
    result = create_task("Write docs", "high")
    assert result["id"] == "1"
    assert "Write docs" in result["task"]
    assert "(high)" in result["task"]


def test_list_tasks():
    setup()
    create_task("Task A")
    create_task("Task B")
    tasks = list_tasks()
    assert len(tasks) == 2


def test_list_tasks_with_filter():
    setup()
    create_task("Task A")
    result = complete_task("1")
    todo_tasks = list_tasks(status_filter="todo")
    done_tasks = list_tasks(status_filter="done")
    assert len(todo_tasks) == 0
    assert len(done_tasks) == 1


def test_complete_task():
    setup()
    create_task("Finish PR")
    result = complete_task("1")
    assert "[x]" in result["task"]


if __name__ == "__main__":
    test_create_task()
    test_list_tasks()
    test_list_tasks_with_filter()
    test_complete_task()
    print("All tests passed!")
