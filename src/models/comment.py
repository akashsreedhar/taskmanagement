"""Comment model — discussion threads on tasks."""

from datetime import datetime
from typing import List


class Comment:
    def __init__(self, task_id: int, author: str, content: str):
        self.id         = None
        self.task_id    = task_id
        self.author     = author
        self.content    = content
        self.edited     = False
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        self.reactions: dict = {}
        self.mentions: List[str] = []

    def edit(self, new_content: str) -> None:
        self.content    = new_content
        self.edited     = True
        self.updated_at = datetime.utcnow()

    def add_reaction(self, emoji: str, username: str) -> None:
        self.reactions.setdefault(emoji, [])
        if username not in self.reactions[emoji]:
            self.reactions[emoji].append(username)

    def extract_mentions(self) -> List[str]:
        """Parse @username mentions from content."""
        import re
        self.mentions = re.findall(r'@(\w+)', self.content)
        return self.mentions

    def to_dict(self) -> dict:
        return {
            "id":         self.id,
            "task_id":    self.task_id,
            "author":     self.author,
            "content":    self.content,
            "edited":     self.edited,
            "reactions":  self.reactions,
            "mentions":   self.mentions,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

    def __repr__(self):
        return f"Comment(author={self.author!r}, task_id={self.task_id})"


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited


    def word_count(self) -> int:
        """Return word count of comment content."""
        return len(self.content.split())


    def is_edited(self) -> bool:
        """Return True if the comment has been modified."""
        return self.edited
