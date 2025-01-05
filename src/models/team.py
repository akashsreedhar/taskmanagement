"""Team model — group users into collaborative teams."""

from datetime import datetime
from typing import List, Optional


class Team:
    def __init__(self, name: str, owner: str = ""):
        self.id          = None
        self.name        = name
        self.owner       = owner
        self.members: List[str] = []
        self.description = ""
        self.avatar_url  = ""
        self.created_at  = datetime.utcnow()
        self.is_active   = True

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

    def member_count(self) -> int:
        return len(self.members)

    def to_dict(self) -> dict:
        return {
            "id":          self.id,
            "name":        self.name,
            "owner":       self.owner,
            "members":     self.members,
            "description": self.description,
            "created_at":  self.created_at.isoformat(),
            "is_active":   self.is_active,
        }

    def __repr__(self):
        return f"Team(name={self.name!r}, members={len(self.members)})"
