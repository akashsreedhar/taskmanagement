"""TaskManagement — entry point."""

from src.core.database import Database
from src.services.task_service import TaskService
from src.services.project_service import ProjectService
from src.services.user_service import UserService
from src.auth.auth_manager import AuthManager
from src.notifications.notifier import Notifier
from src.reports.report_generator import ReportGenerator


def create_app(db_path: str = "taskmanagement.db"):
    db = Database(db_path)
    db.connect()
    db.initialize_schema()
    return {
        "db":       db,
        "tasks":    TaskService(db),
        "projects": ProjectService(db),
        "users":    UserService(db),
        "auth":     AuthManager(),
        "notifier": Notifier(),
        "reports":  ReportGenerator(db),
    }


if __name__ == "__main__":
    app = create_app()
    print("TaskManagement initialized successfully.")
    print("Services ready: tasks, projects, users, auth, notifications, reports")
