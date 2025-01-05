"""Tests for task service."""

import pytest
from src.core.database import Database
from src.services.task_service import TaskService


@pytest.fixture
def db():
    d = Database(":memory:")
    d.connect()
    d.initialize_schema()
    yield d
    d.disconnect()


@pytest.fixture
def task_service(db):
    return TaskService(db)


def test_create_task(task_service):
    task = task_service.create("Test Task", "A description", "high")
    assert task["title"] == "Test Task"
    assert task["priority"] == "high"
    assert task["status"] == "todo"


def test_get_task(task_service):
    created = task_service.create("My Task")
    fetched = task_service.get_by_id(created["id"])
    assert fetched["title"] == "My Task"


def test_update_status(task_service):
    task = task_service.create("Task")
    updated = task_service.update_status(task["id"], "in_progress")
    assert updated["status"] == "in_progress"


def test_delete_task(task_service):
    task = task_service.create("Task to delete")
    task_service.delete(task["id"])
    assert task_service.get_by_id(task["id"]) is None


def test_search_tasks(task_service):
    task_service.create("Fix login bug")
    task_service.create("Add signup form")
    results = task_service.search("login")
    assert len(results) == 1
    assert results[0]["title"] == "Fix login bug"


def test_get_by_status(task_service):
    task_service.create("Task A")
    task_service.create("Task B")
    t = task_service.create("Task C")
    task_service.update_status(t["id"], "done")
    done = task_service.get_by_status("done")
    assert len(done) == 1


def test_assign_task(task_service):
    task = task_service.create("Assignable")
    updated = task_service.assign(task["id"], "alice")
    assert updated["assignee"] == "alice"


def test_get_all_tasks(task_service):
    task_service.create("T1")
    task_service.create("T2")
    task_service.create("T3")
    all_tasks = task_service.get_all()
    assert len(all_tasks) >= 3
