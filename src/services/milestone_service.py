"""Milestone service — project milestone tracking."""

from datetime import datetime
from typing import List, Optional
from src.core.database import Database


class MilestoneService:
    def __init__(self, db: Database):
        self.db = db
        self._ensure_table()

    def _ensure_table(self):
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS milestones (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                title       TEXT NOT NULL,
                project_id  INTEGER REFERENCES projects(id),
                description TEXT DEFAULT '',
                due_date    TEXT,
                is_closed   INTEGER DEFAULT 0,
                created_at  TEXT NOT NULL
            )
        """)
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS milestone_tasks (
                milestone_id INTEGER REFERENCES milestones(id),
                task_id      INTEGER REFERENCES tasks(id),
                PRIMARY KEY (milestone_id, task_id)
            )
        """)
        self.db.commit()

    def create(self, title: str, project_id: int,
               description: str = "", due_date: str = None) -> dict:
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            """INSERT INTO milestones (title, project_id, description, due_date, created_at)
               VALUES (?,?,?,?,?)""",
            (title, project_id, description, due_date, now)
        )
        self.db.commit()
        return self.get_by_id(cursor.lastrowid)

    def get_by_id(self, milestone_id: int) -> Optional[dict]:
        return self.db.fetchone("SELECT * FROM milestones WHERE id=?", (milestone_id,))

    def get_by_project(self, project_id: int) -> List[dict]:
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE project_id=? ORDER BY due_date",
            (project_id,)
        )

    def close(self, milestone_id: int) -> Optional[dict]:
        self.db.execute(
            "UPDATE milestones SET is_closed=1 WHERE id=?", (milestone_id,)
        )
        self.db.commit()
        return self.get_by_id(milestone_id)

    def reopen(self, milestone_id: int) -> Optional[dict]:
        self.db.execute(
            "UPDATE milestones SET is_closed=0 WHERE id=?", (milestone_id,)
        )
        self.db.commit()
        return self.get_by_id(milestone_id)

    def add_task(self, milestone_id: int, task_id: int) -> bool:
        try:
            self.db.execute(
                "INSERT INTO milestone_tasks (milestone_id, task_id) VALUES (?,?)",
                (milestone_id, task_id)
            )
            self.db.commit()
            return True
        except Exception:
            return False

    def progress(self, milestone_id: int) -> float:
        tasks = self.db.fetchall(
            """SELECT t.status FROM tasks t
               JOIN milestone_tasks mt ON t.id = mt.task_id
               WHERE mt.milestone_id=?""",
            (milestone_id,)
        )
        if not tasks:
            return 0.0
        done = sum(1 for t in tasks if t["status"] == "done")
        return round(done / len(tasks) * 100, 1)

    def get_open(self, project_id: int) -> List[dict]:
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE project_id=? AND is_closed=0",
            (project_id,)
        )

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)

    def get_overdue(self) -> list:
        """Return open milestones past their due date."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM milestones WHERE due_date<? AND is_closed=0", (now,))

    def update_due_date(self, milestone_id: int, due_date: str) -> dict:
        """Update a milestone due date."""
        self.db.execute(
            "UPDATE milestones SET due_date=? WHERE id=?", (due_date, milestone_id))
        self.db.commit()
        return self.get_by_id(milestone_id)
