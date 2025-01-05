"""Attachment model — files linked to tasks."""

from datetime import datetime


class Attachment:
    def __init__(self, filename: str, url: str, task_id: int = None,
                 uploader: str = "", size_bytes: int = 0):
        self.id          = None
        self.filename    = filename
        self.url         = url
        self.task_id     = task_id
        self.uploader    = uploader
        self.size_bytes  = size_bytes
        self.mime_type   = ""
        self.created_at  = datetime.utcnow()

    def size_human(self) -> str:
        """Return human-readable file size."""
        if self.size_bytes < 1024:
            return f"{self.size_bytes}B"
        elif self.size_bytes < 1024 ** 2:
            return f"{self.size_bytes / 1024:.1f}KB"
        return f"{self.size_bytes / 1024**2:.1f}MB"

    def to_dict(self) -> dict:
        return {
            "id":         self.id,
            "filename":   self.filename,
            "url":        self.url,
            "task_id":    self.task_id,
            "uploader":   self.uploader,
            "size_bytes": self.size_bytes,
            "size_human": self.size_human(),
            "mime_type":  self.mime_type,
            "created_at": self.created_at.isoformat(),
        }

    def __repr__(self):
        return f"Attachment(filename={self.filename!r}, size={self.size_human()})"
