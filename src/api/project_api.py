"""Project API layer — request/response handling for project endpoints."""

from src.services.project_service import ProjectService
from src.utils.validators import sanitize_string, validate_color
from src.auth.auth_manager import AuthManager


class ProjectAPI:
    def __init__(self, project_service: ProjectService, auth: AuthManager):
        self.projects = project_service
        self.auth     = auth

    def _require_auth(self, token: str) -> dict:
        session = self.auth.validate_token(token)
        if not session:
            raise PermissionError("Invalid or expired token")
        return session

    def create_project(self, token: str, name: str,
                       description: str = "", color: str = "#4A90D9") -> dict:
        session = self._require_auth(token)
        if not name.strip():
            return {"error": "Project name is required"}
        if not validate_color(color):
            color = "#4A90D9"
        return self.projects.create(
            sanitize_string(name), sanitize_string(description),
            session["username"], color
        )

    def get_project(self, token: str, project_id: int) -> dict:
        self._require_auth(token)
        proj = self.projects.get_by_id(project_id)
        return proj or {"error": "Project not found"}

    def list_projects(self, token: str, include_archived: bool = False) -> list:
        self._require_auth(token)
        return self.projects.get_all(include_archived)

    def archive_project(self, token: str, project_id: int) -> dict:
        session = self._require_auth(token)
        result = self.projects.archive(project_id)
        return result or {"error": "Project not found"}

    def delete_project(self, token: str, project_id: int) -> dict:
        session = self._require_auth(token)
        self.projects.delete(project_id)
        return {"success": True}

    def project_stats(self, token: str, project_id: int) -> dict:
        self._require_auth(token)
        return {
            "task_counts":    self.projects.get_task_count(project_id),
            "completion_rate": self.projects.completion_rate(project_id),
            "members":        self.projects.get_members(project_id),
        }
