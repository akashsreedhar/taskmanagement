"""Activity log service — audit trail and history tracking."""

from datetime import datetime
from typing import List, Optional
from src.core.database import Database


class ActivityService:
    def __init__(self, db: Database):
        self.db = db
        self._ensure_table()

    def _ensure_table(self):
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS activity_logs (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                actor       TEXT NOT NULL,
                action      TEXT NOT NULL,
                entity_type TEXT NOT NULL,
                entity_id   INTEGER,
                details     TEXT DEFAULT '{}',
                ip_address  TEXT DEFAULT '',
                created_at  TEXT NOT NULL
            )
        """)
        self.db.commit()

    def log(self, actor: str, action: str, entity_type: str,
            entity_id: int = None, details: dict = None) -> dict:
        import json
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            """INSERT INTO activity_logs
               (actor, action, entity_type, entity_id, details, created_at)
               VALUES (?,?,?,?,?,?)""",
            (actor, action, entity_type, entity_id,
             json.dumps(details or {}), now)
        )
        self.db.commit()
        return {"id": cursor.lastrowid, "actor": actor, "action": action}

    def get_for_entity(self, entity_type: str, entity_id: int) -> List[dict]:
        return self.db.fetchall(
            """SELECT * FROM activity_logs
               WHERE entity_type=? AND entity_id=? ORDER BY created_at DESC""",
            (entity_type, entity_id)
        )

    def get_for_actor(self, actor: str, limit: int = 50) -> List[dict]:
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE actor=? ORDER BY created_at DESC LIMIT ?",
            (actor, limit)
        )

    def get_recent(self, limit: int = 100) -> List[dict]:
        return self.db.fetchall(
            "SELECT * FROM activity_logs ORDER BY created_at DESC LIMIT ?",
            (limit,)
        )

    def get_by_action(self, action: str) -> List[dict]:
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE action=? ORDER BY created_at DESC",
            (action,)
        )

    def count_by_actor(self) -> List[dict]:
        return self.db.fetchall(
            "SELECT actor, COUNT(*) as n FROM activity_logs GROUP BY actor ORDER BY n DESC"
        )

    def clear_old(self, days: int = 90) -> int:
        from datetime import timedelta
        cutoff = (datetime.utcnow() - timedelta(days=days)).isoformat()
        cursor = self.db.execute(
            "DELETE FROM activity_logs WHERE created_at < ?", (cutoff,)
        )
        self.db.commit()
        return cursor.rowcount

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0

    def get_today(self) -> list:
        """Return all activity logs from today."""
        return self.db.fetchall(
            "SELECT * FROM activity_logs WHERE date(created_at)=date('now') ORDER BY created_at DESC")

    def count_actions(self, action: str) -> int:
        """Return total count of a specific action."""
        row = self.db.fetchone(
            "SELECT COUNT(*) as n FROM activity_logs WHERE action=?", (action,))
        return row["n"] if row else 0
