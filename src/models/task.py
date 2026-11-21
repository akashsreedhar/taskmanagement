"""Task model — core data structure for the task management system."""

from datetime import datetime
from enum import Enum
from typing import Optional, List


class Priority(Enum):
    LOW    = "low"
    MEDIUM = "medium"
    HIGH   = "high"
    URGENT = "urgent"


class Status(Enum):
    TODO        = "todo"
    IN_PROGRESS = "in_progress"
    REVIEW      = "review"
    DONE        = "done"
    CANCELLED   = "cancelled"


class Task:
    def __init__(self, title: str, description: str = "",
                 priority: Priority = Priority.MEDIUM,
                 assignee: str = "", tags: List[str] = None):
        self.id          = None
        self.title       = title
        self.description = description
        self.priority    = priority
        self.status      = Status.TODO
        self.assignee    = assignee
        self.tags        = tags or []
        self.created_at  = datetime.utcnow()
        self.updated_at  = datetime.utcnow()
        self.due_date: Optional[datetime] = None
        self.subtasks: List["Task"] = []
        self.comments: List[dict]   = []
        self.attachments: List[str] = []

    def to_dict(self) -> dict:
        return {
            "id":          self.id,
            "title":       self.title,
            "description": self.description,
            "priority":    self.priority.value,
            "status":      self.status.value,
            "assignee":    self.assignee,
            "tags":        self.tags,
            "created_at":  self.created_at.isoformat(),
            "updated_at":  self.updated_at.isoformat(),
            "due_date":    self.due_date.isoformat() if self.due_date else None,
        }

    def __repr__(self):
        return f"Task(id={self.id}, title={self.title!r}, status={self.status.value})"


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def add_tag(self, tag: str) -> None:
        """Add a tag to this task if not already present."""
        if tag not in self.tags:
            self.tags.append(tag)


    def remove_tag(self, tag: str) -> bool:
        """Remove a tag from this task; returns False if not found."""
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False


    def is_overdue(self) -> bool:
        """Return True if task has a past due date and is not done."""
        from datetime import datetime
        if not self.due_date:
            return False
        return self.due_date < datetime.utcnow() and self.status.value != "done"


    def mark_done(self) -> None:
        """Set task status to done and update timestamp."""
        from datetime import datetime
        self.status = __import__("src.models.task", fromlist=["Status"]).Status.DONE
        self.updated_at = datetime.utcnow()


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask


    def priority_level(self) -> int:
        """Return numeric priority (0=low, 3=urgent) for sorting."""
        return {"low": 0, "medium": 1, "high": 2, "urgent": 3}.get(
            self.priority.value, 1)


    def age_days(self) -> int:
        """Return number of days since task creation."""
        from datetime import datetime
        return (datetime.utcnow() - self.created_at).days


    def add_subtask(self, title: str) -> "Task":
        """Create and attach a subtask."""
        subtask = Task(title)
        self.subtasks.append(subtask)
        return subtask
