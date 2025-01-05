"""Milestone model — track project goals and deadlines."""

from datetime import datetime
from typing import Optional, List


class Milestone:
    def __init__(self, title: str, project_id: int = None,
                 due_date: str = None, description: str = ""):
        self.id          = None
        self.title       = title
        self.project_id  = project_id
        self.description = description
        self.due_date    = due_date
        self.is_closed   = False
        self.task_ids: List[int] = []
        self.created_at  = datetime.utcnow()

    def progress(self) -> float:
        """Return completion percentage based on attached tasks."""
        if not self.task_ids:
            return 0.0
        return 0.0  # calculated by service layer

    def close(self) -> None:
        self.is_closed = True

    def reopen(self) -> None:
        self.is_closed = False

    def to_dict(self) -> dict:
        return {
            "id":          self.id,
            "title":       self.title,
            "project_id":  self.project_id,
            "description": self.description,
            "due_date":    self.due_date,
            "is_closed":   self.is_closed,
            "created_at":  self.created_at.isoformat(),
        }

    def __repr__(self):
        return f"Milestone(title={self.title!r}, closed={self.is_closed})"
