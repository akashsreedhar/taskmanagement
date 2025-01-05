"""Tests for project service."""

import pytest
from src.core.database import Database
from src.services.project_service import ProjectService


@pytest.fixture
def db():
    d = Database(":memory:")
    d.connect()
    d.initialize_schema()
    yield d
    d.disconnect()


@pytest.fixture
def project_service(db):
    return ProjectService(db)


def test_create_project(project_service):
    proj = project_service.create("Alpha", "First project", "alice")
    assert proj["name"] == "Alpha"
    assert proj["owner"] == "alice"
    assert proj["is_archived"] == 0


def test_get_project(project_service):
    created = project_service.create("Beta", owner="bob")
    fetched = project_service.get_by_id(created["id"])
    assert fetched["name"] == "Beta"


def test_archive_project(project_service):
    proj = project_service.create("Gamma", owner="alice")
    archived = project_service.archive(proj["id"])
    assert archived["is_archived"] == 1


def test_delete_project(project_service):
    proj = project_service.create("Delta", owner="alice")
    project_service.delete(proj["id"])
    assert project_service.get_by_id(proj["id"]) is None


def test_search_projects(project_service):
    project_service.create("Frontend App", owner="alice")
    project_service.create("Backend API", owner="bob")
    results = project_service.search("Frontend")
    assert len(results) == 1


def test_get_all_excludes_archived(project_service):
    project_service.create("Active", owner="alice")
    p = project_service.create("Archived", owner="bob")
    project_service.archive(p["id"])
    active = project_service.get_all(include_archived=False)
    assert all(proj["is_archived"] == 0 for proj in active)
