"""Task API layer — request/response handling for task endpoints."""

from src.services.task_service import TaskService
from src.utils.validators import validate_priority, validate_status, sanitize_string
from src.auth.auth_manager import AuthManager


class TaskAPI:
    def __init__(self, task_service: TaskService, auth: AuthManager):
        self.tasks = task_service
        self.auth  = auth

    def _require_auth(self, token: str) -> dict:
        session = self.auth.validate_token(token)
        if not session:
            raise PermissionError("Invalid or expired token")
        return session

    def create_task(self, token: str, title: str, description: str = "",
                    priority: str = "medium", assignee: str = "",
                    project_id: int = None, due_date: str = None) -> dict:
        self._require_auth(token)
        if not title.strip():
            return {"error": "Title is required"}
        if not validate_priority(priority):
            return {"error": f"Invalid priority: {priority}"}
        return self.tasks.create(
            sanitize_string(title), sanitize_string(description),
            priority, assignee, project_id, due_date
        )

    def get_task(self, token: str, task_id: int) -> dict:
        self._require_auth(token)
        task = self.tasks.get_by_id(task_id)
        if not task:
            return {"error": "Task not found"}
        return task

    def list_tasks(self, token: str, project_id: int = None,
                   status: str = None, page: int = 1) -> dict:
        self._require_auth(token)
        tasks = self.tasks.get_all(project_id)
        if status:
            tasks = [t for t in tasks if t["status"] == status]
        from src.utils.helpers import paginate
        return paginate(tasks, page)

    def update_status(self, token: str, task_id: int, status: str) -> dict:
        self._require_auth(token)
        if not validate_status(status):
            return {"error": f"Invalid status: {status}"}
        result = self.tasks.update_status(task_id, status)
        return result or {"error": "Task not found"}

    def assign_task(self, token: str, task_id: int, assignee: str) -> dict:
        self._require_auth(token)
        result = self.tasks.assign(task_id, assignee)
        return result or {"error": "Task not found"}

    def delete_task(self, token: str, task_id: int) -> dict:
        session = self._require_auth(token)
        self.tasks.delete(task_id)
        return {"success": True, "deleted_by": session["username"]}

    def search_tasks(self, token: str, query: str) -> list:
        self._require_auth(token)
        return self.tasks.search(query)
