"""Report generation for task analytics and summaries."""

from datetime import datetime
from typing import List
from src.core.database import Database


class ReportGenerator:
    def __init__(self, db: Database):
        self.db = db

    def task_summary(self, project_id: int = None) -> dict:
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as count FROM tasks {where} GROUP BY status",
            params
        )
        return {r["status"]: r["count"] for r in rows}

    def priority_breakdown(self, project_id: int = None) -> dict:
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT priority, COUNT(*) as count FROM tasks {where} GROUP BY priority",
            params
        )
        return {r["priority"]: r["count"] for r in rows}

    def assignee_workload(self) -> List[dict]:
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as total,
               SUM(CASE WHEN status = 'done' THEN 1 ELSE 0 END) as completed
               FROM tasks WHERE assignee != '' GROUP BY assignee ORDER BY total DESC"""
        )

    def overdue_report(self) -> List[dict]:
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date < ? AND status NOT IN ('done', 'cancelled')",
            (now,)
        )

    def completion_rate(self, project_id: int = None) -> float:
        summary = self.task_summary(project_id)
        total = sum(summary.values())
        if total == 0:
            return 0.0
        done = summary.get("done", 0)
        return round(done / total * 100, 1)

    def weekly_created(self) -> List[dict]:
        return self.db.fetchall(
            """SELECT date(created_at) as day, COUNT(*) as count
               FROM tasks
               WHERE created_at >= date('now', '-7 days')
               GROUP BY day ORDER BY day"""
        )

    def project_health(self) -> List[dict]:
        projects = self.db.fetchall("SELECT id, name FROM projects WHERE is_archived = 0")
        result = []
        for p in projects:
            summary = self.task_summary(p["id"])
            total = sum(summary.values())
            result.append({
                "project":         p["name"],
                "total_tasks":     total,
                "completion_rate": self.completion_rate(p["id"]),
                "status_breakdown": summary,
            })
        return result

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def top_contributors(self, limit: int = 10) -> list:
        """Return users who completed the most tasks."""
        return self.db.fetchall(
            """SELECT assignee, COUNT(*) as completed FROM tasks
               WHERE status='done' AND assignee!=''
               GROUP BY assignee ORDER BY completed DESC LIMIT ?""",
            (limit,))

    def average_completion_time(self) -> float:
        """Return average days from creation to completion."""
        rows = self.db.fetchall(
            """SELECT julianday(updated_at) - julianday(created_at) as days
               FROM tasks WHERE status='done'""")
        if not rows:
            return 0.0
        return round(sum(r["days"] for r in rows) / len(rows), 1)

    def tasks_by_month(self) -> list:
        """Return task creation counts grouped by month."""
        return self.db.fetchall(
            """SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count
               FROM tasks GROUP BY month ORDER BY month""")

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def sprint_report(self, sprint_id: int) -> dict:
        """Return a detailed sprint performance report."""
        tasks = self.db.fetchall(
            """SELECT t.* FROM tasks t
               JOIN sprint_tasks st ON t.id=st.task_id
               WHERE st.sprint_id=?""", (sprint_id,))
        total = len(tasks)
        done  = sum(1 for t in tasks if t["status"]=="done")
        return {
            "total": total, "done": done,
            "completion_rate": round(done/total*100,1) if total else 0,
            "by_priority": {p: sum(1 for t in tasks if t["priority"]==p)
                            for p in ("urgent","high","medium","low")},
        }

    def label_distribution(self) -> list:
        """Return task count per label."""
        return self.db.fetchall(
            """SELECT l.name, l.color, COUNT(tl.task_id) as count
               FROM labels l LEFT JOIN task_labels tl ON l.id=tl.label_id
               GROUP BY l.id ORDER BY count DESC""")

    def daily_activity(self, days: int = 30) -> list:
        """Return task creation and completion counts per day."""
        return self.db.fetchall(
            """SELECT date(created_at) as day,
               COUNT(*) as created,
               SUM(CASE WHEN status='done' THEN 1 ELSE 0 END) as completed
               FROM tasks
               WHERE created_at >= date('now', ?)
               GROUP BY day ORDER BY day""",
            (f"-{days} days",))

    def user_productivity_1178(self):
        """Score users by task throughput."""
        pass

    def backlog_size_8195(self):
        """Return count of todo tasks per project."""
        pass

    def tasks_created_vs_done_5202(self):
        """Compare creation vs completion rates."""
        pass

    def team_workload_4575(self):
        """Return task count per team member."""
        pass

    def priority_aging_7279(self):
        """Return avg age of tasks by priority."""
        pass

    def user_productivity_1178(self):
        """Score users by task throughput."""
        pass

    def backlog_size_8195(self):
        """Return count of todo tasks per project."""
        pass

    def tasks_created_vs_done_5202(self):
        """Compare creation vs completion rates."""
        pass

    def team_workload_4575(self):
        """Return task count per team member."""
        pass

    def priority_aging_7279(self):
        """Return avg age of tasks by priority."""
        pass

    def user_productivity_1178(self):
        """Score users by task throughput."""
        pass

    def backlog_size_8195(self):
        """Return count of todo tasks per project."""
        pass

    def tasks_created_vs_done_5202(self):
        """Compare creation vs completion rates."""
        pass

    def team_workload_4575(self):
        """Return task count per team member."""
        pass

    def priority_aging_7279(self):
        """Return avg age of tasks by priority."""
        pass

    def user_productivity_1178(self):
        """Score users by task throughput."""
        pass

    def backlog_size_8195(self):
        """Return count of todo tasks per project."""
        pass

    def tasks_created_vs_done_5202(self):
        """Compare creation vs completion rates."""
        pass

    def team_workload_4575(self):
        """Return task count per team member."""
        pass

    def priority_aging_7279(self):
        """Return avg age of tasks by priority."""
        pass
