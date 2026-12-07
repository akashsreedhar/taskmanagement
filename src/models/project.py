"""Project model — groups tasks into organized workspaces."""

from datetime import datetime
from typing import List, Optional


class Project:
    def __init__(self, name: str, description: str = "", owner: str = ""):
        self.id          = None
        self.name        = name
        self.description = description
        self.owner       = owner
        self.members: List[str]  = []
        self.task_ids: List[int] = []
        self.is_archived = False
        self.created_at  = datetime.utcnow()
        self.updated_at  = datetime.utcnow()
        self.deadline: Optional[datetime] = None
        self.color       = "#4A90D9"
        self.tags: List[str] = []

    def add_member(self, username: str) -> bool:
        if username not in self.members:
            self.members.append(username)
            return True
        return False

    def remove_member(self, username: str) -> bool:
        if username in self.members:
            self.members.remove(username)
            return True
        return False

    def to_dict(self) -> dict:
        return {
            "id":          self.id,
            "name":        self.name,
            "description": self.description,
            "owner":       self.owner,
            "members":     self.members,
            "is_archived": self.is_archived,
            "created_at":  self.created_at.isoformat(),
            "color":       self.color,
            "tags":        self.tags,
        }

    def __repr__(self):
        return f"Project(name={self.name!r}, members={len(self.members)})"


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def task_count(self) -> int:
        """Return number of tracked task IDs in this project."""
        return len(self.task_ids)


    def is_member(self, username: str) -> bool:
        """Return True if the username is a member of this project."""
        return username in self.members or username == self.owner


    def set_deadline(self, deadline_str: str) -> bool:
        """Parse and set the project deadline from a date string."""
        from datetime import datetime
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                self.deadline = datetime.strptime(deadline_str, fmt)
                return True
            except ValueError:
                continue
        return False


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True


    def days_until_deadline(self) -> int:
        """Return days until project deadline, or -1 if no deadline."""
        if not self.deadline:
            return -1
        from datetime import datetime
        return max(0, (self.deadline - datetime.utcnow()).days)


    def archive(self) -> None:
        """Mark this project as archived."""
        self.is_archived = True
