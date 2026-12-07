"""Activity log model — audit trail for all changes."""

from datetime import datetime


class ActivityLog:
    def __init__(self, actor: str, action: str, entity_type: str,
                 entity_id: int, details: dict = None):
        self.id          = None
        self.actor       = actor
        self.action      = action
        self.entity_type = entity_type
        self.entity_id   = entity_id
        self.details     = details or {}
        self.ip_address  = ""
        self.created_at  = datetime.utcnow()

    @classmethod
    def task_created(cls, actor: str, task_id: int, title: str) -> "ActivityLog":
        return cls(actor, "task.created", "task", task_id,
                   {"title": title})

    @classmethod
    def task_status_changed(cls, actor: str, task_id: int,
                            old: str, new: str) -> "ActivityLog":
        return cls(actor, "task.status_changed", "task", task_id,
                   {"from": old, "to": new})

    @classmethod
    def task_assigned(cls, actor: str, task_id: int, assignee: str) -> "ActivityLog":
        return cls(actor, "task.assigned", "task", task_id,
                   {"assignee": assignee})

    def to_dict(self) -> dict:
        return {
            "id":          self.id,
            "actor":       self.actor,
            "action":      self.action,
            "entity_type": self.entity_type,
            "entity_id":   self.entity_id,
            "details":     self.details,
            "created_at":  self.created_at.isoformat(),
        }

    def __repr__(self):
        return f"ActivityLog(actor={self.actor!r}, action={self.action!r})"


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)


    @classmethod
    def project_created(cls, actor: str, project_id: int, name: str) -> "ActivityLog":
        """Create a project creation activity log entry."""
        return cls(actor, "project.created", "project", project_id, {"name": name})


    @classmethod
    def comment_added(cls, actor: str, task_id: int) -> "ActivityLog":
        """Create a comment activity log entry."""
        return cls(actor, "comment.added", "task", task_id)
