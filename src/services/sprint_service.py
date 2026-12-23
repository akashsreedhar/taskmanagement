"""Sprint service — agile sprint management."""

from datetime import datetime
from typing import List, Optional
from src.core.database import Database


class SprintService:
    def __init__(self, db: Database):
        self.db = db
        self._ensure_table()

    def _ensure_table(self):
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS sprints (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                name        TEXT NOT NULL,
                project_id  INTEGER REFERENCES projects(id),
                start_date  TEXT,
                end_date    TEXT,
                status      TEXT DEFAULT 'planned',
                goal        TEXT DEFAULT '',
                created_at  TEXT NOT NULL
            )
        """)
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS sprint_tasks (
                sprint_id INTEGER REFERENCES sprints(id),
                task_id   INTEGER REFERENCES tasks(id),
                PRIMARY KEY (sprint_id, task_id)
            )
        """)
        self.db.commit()

    def create(self, name: str, project_id: int,
               start_date: str = None, end_date: str = None,
               goal: str = "") -> dict:
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            """INSERT INTO sprints (name, project_id, start_date, end_date, goal, created_at)
               VALUES (?,?,?,?,?,?)""",
            (name, project_id, start_date, end_date, goal, now)
        )
        self.db.commit()
        return self.get_by_id(cursor.lastrowid)

    def get_by_id(self, sprint_id: int) -> Optional[dict]:
        return self.db.fetchone("SELECT * FROM sprints WHERE id=?", (sprint_id,))

    def get_by_project(self, project_id: int) -> List[dict]:
        return self.db.fetchall(
            "SELECT * FROM sprints WHERE project_id=? ORDER BY created_at DESC",
            (project_id,)
        )

    def activate(self, sprint_id: int) -> Optional[dict]:
        self.db.execute(
            "UPDATE sprints SET status='active' WHERE id=?", (sprint_id,)
        )
        self.db.commit()
        return self.get_by_id(sprint_id)

    def complete(self, sprint_id: int) -> Optional[dict]:
        self.db.execute(
            "UPDATE sprints SET status='completed' WHERE id=?", (sprint_id,)
        )
        self.db.commit()
        return self.get_by_id(sprint_id)

    def add_task(self, sprint_id: int, task_id: int) -> bool:
        try:
            self.db.execute(
                "INSERT INTO sprint_tasks (sprint_id, task_id) VALUES (?,?)",
                (sprint_id, task_id)
            )
            self.db.commit()
            return True
        except Exception:
            return False

    def remove_task(self, sprint_id: int, task_id: int) -> bool:
        self.db.execute(
            "DELETE FROM sprint_tasks WHERE sprint_id=? AND task_id=?",
            (sprint_id, task_id)
        )
        self.db.commit()
        return True

    def get_tasks(self, sprint_id: int) -> List[dict]:
        return self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id = st.task_id
               WHERE st.sprint_id=?""",
            (sprint_id,)
        )

    def burndown(self, sprint_id: int) -> dict:
        tasks = self.get_tasks(sprint_id)
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"] == "done")
        return {"total": total, "done": done, "remaining": total - done}

    def get_active(self, project_id: int) -> Optional[dict]:
        return self.db.fetchone(
            "SELECT * FROM sprints WHERE project_id=? AND status='active'",
            (project_id,)
        )

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)

    def get_velocity(self, project_id: int, last_n: int = 3) -> float:
        """Calculate average velocity from last N completed sprints."""
        sprints = self.db.fetchall(
            "SELECT id FROM sprints WHERE project_id=? AND status='completed' ORDER BY created_at DESC LIMIT ?",
            (project_id, last_n))
        if not sprints:
            return 0.0
        totals = [len(self.get_tasks(s["id"])) for s in sprints]
        return sum(totals) / len(totals)

    def get_sprint_summary(self, sprint_id: int) -> dict:
        """Return a full summary of a sprint."""
        sprint = self.get_by_id(sprint_id)
        if not sprint:
            return {}
        burndown = self.burndown(sprint_id)
        return {**sprint, **burndown}

    def days_remaining(self, sprint_id: int) -> int:
        """Return days until sprint ends."""
        sprint = self.get_by_id(sprint_id)
        if not sprint or not sprint.get("end_date"):
            return -1
        from datetime import datetime
        end = datetime.fromisoformat(sprint["end_date"])
        return max(0, (end - datetime.utcnow()).days)
