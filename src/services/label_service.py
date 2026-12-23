"""Label service — manage task labels and tags."""

from datetime import datetime
from typing import List, Optional
from src.core.database import Database


class LabelService:
    def __init__(self, db: Database):
        self.db = db
        self._ensure_table()

    def _ensure_table(self):
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS labels (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                name        TEXT NOT NULL,
                color       TEXT DEFAULT '#cccccc',
                description TEXT DEFAULT '',
                created_at  TEXT NOT NULL
            )
        """)
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS task_labels (
                task_id  INTEGER REFERENCES tasks(id),
                label_id INTEGER REFERENCES labels(id),
                PRIMARY KEY (task_id, label_id)
            )
        """)
        self.db.commit()

    def create(self, name: str, color: str = "#cccccc",
               description: str = "") -> dict:
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO labels (name, color, description, created_at) VALUES (?,?,?,?)",
            (name, color, description, now)
        )
        self.db.commit()
        return self.get_by_id(cursor.lastrowid)

    def get_by_id(self, label_id: int) -> Optional[dict]:
        return self.db.fetchone("SELECT * FROM labels WHERE id=?", (label_id,))

    def get_all(self) -> List[dict]:
        return self.db.fetchall("SELECT * FROM labels ORDER BY name")

    def attach(self, task_id: int, label_id: int) -> bool:
        try:
            self.db.execute(
                "INSERT INTO task_labels (task_id, label_id) VALUES (?,?)",
                (task_id, label_id)
            )
            self.db.commit()
            return True
        except Exception:
            return False

    def detach(self, task_id: int, label_id: int) -> bool:
        self.db.execute(
            "DELETE FROM task_labels WHERE task_id=? AND label_id=?",
            (task_id, label_id)
        )
        self.db.commit()
        return True

    def get_labels_for_task(self, task_id: int) -> List[dict]:
        return self.db.fetchall(
            """SELECT l.* FROM labels l
               JOIN task_labels tl ON l.id = tl.label_id
               WHERE tl.task_id=?""",
            (task_id,)
        )

    def get_tasks_with_label(self, label_id: int) -> List[dict]:
        return self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN task_labels tl ON t.id = tl.task_id
               WHERE tl.label_id=?""",
            (label_id,)
        )

    def delete(self, label_id: int) -> bool:
        self.db.execute("DELETE FROM task_labels WHERE label_id=?", (label_id,))
        self.db.execute("DELETE FROM labels WHERE id=?", (label_id,))
        self.db.commit()
        return True

    def rename(self, label_id: int, new_name: str) -> Optional[dict]:
        self.db.execute("UPDATE labels SET name=? WHERE id=?", (new_name, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)

    def get_popular(self, limit: int = 10) -> list:
        """Return labels ordered by usage frequency."""
        return self.db.fetchall(
            """SELECT l.*, COUNT(tl.task_id) as usage
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY usage DESC LIMIT ?""",
            (limit,))

    def update_color(self, label_id: int, color: str) -> dict:
        """Update a label's color."""
        self.db.execute("UPDATE labels SET color=? WHERE id=?", (color, label_id))
        self.db.commit()
        return self.get_by_id(label_id)
