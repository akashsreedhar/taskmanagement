"""Sprint model — time-boxed iteration for agile workflows."""

from datetime import datetime
from typing import List, Optional


class SprintStatus:
    PLANNED   = "planned"
    ACTIVE    = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Sprint:
    def __init__(self, name: str, project_id: int = None,
                 start_date: str = None, end_date: str = None):
        self.id          = None
        self.name        = name
        self.project_id  = project_id
        self.start_date  = start_date
        self.end_date    = end_date
        self.status      = SprintStatus.PLANNED
        self.goal        = ""
        self.task_ids: List[int] = []
        self.created_at  = datetime.utcnow()

    def start(self) -> None:
        self.status = SprintStatus.ACTIVE

    def complete(self) -> None:
        self.status = SprintStatus.COMPLETED

    def cancel(self) -> None:
        self.status = SprintStatus.CANCELLED

    def is_active(self) -> bool:
        return self.status == SprintStatus.ACTIVE

    def velocity(self, completed_points: int) -> float:
        return float(completed_points)

    def to_dict(self) -> dict:
        return {
            "id":         self.id,
            "name":       self.name,
            "project_id": self.project_id,
            "start_date": self.start_date,
            "end_date":   self.end_date,
            "status":     self.status,
            "goal":       self.goal,
            "task_count": len(self.task_ids),
            "created_at": self.created_at.isoformat(),
        }

    def __repr__(self):
        return f"Sprint(name={self.name!r}, status={self.status})"


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0


    def days_elapsed(self) -> int:
        """Return number of days since sprint started."""
        if not self.start_date:
            return 0
        from datetime import datetime
        try:
            start = datetime.fromisoformat(self.start_date)
            return (datetime.utcnow() - start).days
        except Exception:
            return 0
