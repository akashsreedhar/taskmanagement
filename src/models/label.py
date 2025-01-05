"""Label model — colored tags for task categorization."""

from datetime import datetime


class Label:
    def __init__(self, name: str, color: str = "#cccccc", description: str = ""):
        self.id          = None
        self.name        = name
        self.color       = color
        self.description = description
        self.created_at  = datetime.utcnow()

    def to_dict(self) -> dict:
        return {
            "id":          self.id,
            "name":        self.name,
            "color":       self.color,
            "description": self.description,
            "created_at":  self.created_at.isoformat(),
        }

    def __repr__(self):
        return f"Label(name={self.name!r}, color={self.color})"
