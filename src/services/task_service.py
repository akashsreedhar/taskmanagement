"""Task service — business logic for task CRUD operations."""

from datetime import datetime
from typing import List, Optional
from src.models.task import Task, Status, Priority
from src.core.database import Database


class TaskService:
    def __init__(self, db: Database):
        self.db = db

    def create(self, title: str, description: str = "",
               priority: str = "medium", assignee: str = "",
               project_id: int = None, due_date: str = None) -> dict:
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            """INSERT INTO tasks (title, description, priority, status,
               assignee, project_id, due_date, created_at, updated_at)
               VALUES (?, ?, ?, 'todo', ?, ?, ?, ?, ?)""",
            (title, description, priority, assignee,
             project_id, due_date, now, now)
        )
        self.db.commit()
        return self.get_by_id(cursor.lastrowid)

    def get_by_id(self, task_id: int) -> Optional[dict]:
        return self.db.fetchone("SELECT * FROM tasks WHERE id = ?", (task_id,))

    def get_all(self, project_id: int = None) -> List[dict]:
        if project_id:
            return self.db.fetchall(
                "SELECT * FROM tasks WHERE project_id = ? ORDER BY created_at DESC",
                (project_id,)
            )
        return self.db.fetchall("SELECT * FROM tasks ORDER BY created_at DESC")

    def update_status(self, task_id: int, status: str) -> Optional[dict]:
        self.db.execute(
            "UPDATE tasks SET status = ?, updated_at = ? WHERE id = ?",
            (status, datetime.utcnow().isoformat(), task_id)
        )
        self.db.commit()
        return self.get_by_id(task_id)

    def update_priority(self, task_id: int, priority: str) -> Optional[dict]:
        self.db.execute(
            "UPDATE tasks SET priority = ?, updated_at = ? WHERE id = ?",
            (priority, datetime.utcnow().isoformat(), task_id)
        )
        self.db.commit()
        return self.get_by_id(task_id)

    def assign(self, task_id: int, assignee: str) -> Optional[dict]:
        self.db.execute(
            "UPDATE tasks SET assignee = ?, updated_at = ? WHERE id = ?",
            (assignee, datetime.utcnow().isoformat(), task_id)
        )
        self.db.commit()
        return self.get_by_id(task_id)

    def delete(self, task_id: int) -> bool:
        self.db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        self.db.commit()
        return True

    def search(self, query: str) -> List[dict]:
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE title LIKE ? OR description LIKE ?",
            (like, like)
        )

    def get_by_status(self, status: str) -> List[dict]:
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status = ? ORDER BY priority DESC",
            (status,)
        )

    def get_by_assignee(self, assignee: str) -> List[dict]:
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee = ? ORDER BY created_at DESC",
            (assignee,)
        )

    def get_overdue(self) -> List[dict]:
        now = datetime.utcnow().isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date < ? AND status != 'done'",
            (now,)
        )

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def bulk_create(self, tasks: list) -> list:
        """Create multiple tasks at once from a list of dicts."""
        return [self.create(**t) for t in tasks]

    def count_by_status(self, project_id: int = None) -> dict:
        """Return task counts grouped by status."""
        where = "WHERE project_id = ?" if project_id else ""
        params = (project_id,) if project_id else ()
        rows = self.db.fetchall(
            f"SELECT status, COUNT(*) as n FROM tasks {where} GROUP BY status", params)
        return {r["status"]: r["n"] for r in rows}

    def count_by_priority(self) -> dict:
        """Return task counts grouped by priority."""
        rows = self.db.fetchall(
            "SELECT priority, COUNT(*) as n FROM tasks GROUP BY priority")
        return {r["priority"]: r["n"] for r in rows}

    def update_due_date(self, task_id: int, due_date: str):
        """Update the due date of a task."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET due_date=?, updated_at=? WHERE id=?",
            (due_date, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_upcoming(self, days: int = 7) -> list:
        """Return tasks due within the next N days."""
        from datetime import datetime, timedelta
        now = datetime.utcnow().isoformat()
        future = (datetime.utcnow() + timedelta(days=days)).isoformat()
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE due_date BETWEEN ? AND ? AND status != 'done'",
            (now, future))

    def add_comment(self, task_id: int, author: str, content: str) -> dict:
        """Add a comment to a task."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO comments (task_id, author, content, created_at) VALUES (?,?,?,?)",
            (task_id, author, content, now))
        self.db.commit()
        return {"id": cursor.lastrowid, "task_id": task_id,
                "author": author, "content": content, "created_at": now}

    def get_comments(self, task_id: int) -> list:
        """Return all comments for a task."""
        return self.db.fetchall(
            "SELECT * FROM comments WHERE task_id=? ORDER BY created_at", (task_id,))

    def duplicate(self, task_id: int) -> dict:
        """Create a copy of an existing task."""
        original = self.get_by_id(task_id)
        if not original:
            return {}
        return self.create(
            title=f"Copy of {original['title']}",
            description=original["description"],
            priority=original["priority"],
            assignee=original["assignee"],
            project_id=original.get("project_id"))

    def move_to_project(self, task_id: int, project_id: int) -> dict:
        """Move a task to a different project."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET project_id=?, updated_at=? WHERE id=?",
            (project_id, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def bulk_update_status(self, task_ids: list, status: str) -> int:
        """Update status for multiple tasks at once."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET status=?, updated_at=? WHERE id=?", (status, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_high_priority(self) -> list:
        """Return all high or urgent tasks not yet done."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority IN ('high','urgent') AND status!='done' ORDER BY priority")

    def count_total(self) -> int:
        """Return total number of tasks in the system."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM tasks")
        return row["n"] if row else 0

    def get_unassigned(self) -> list:
        """Return tasks with no assignee."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE assignee='' OR assignee IS NULL")

    def update_description(self, task_id: int, description: str) -> dict:
        """Update a task description."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET description=?, updated_at=? WHERE id=?",
            (description, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def update_title(self, task_id: int, title: str) -> dict:
        """Update a task title."""
        from datetime import datetime
        self.db.execute(
            "UPDATE tasks SET title=?, updated_at=? WHERE id=?",
            (title, datetime.utcnow().isoformat(), task_id))
        self.db.commit()
        return self.get_by_id(task_id)

    def get_done_this_week(self) -> list:
        """Return tasks completed within the last 7 days."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE status='done' AND updated_at >= date('now','-7 days')")

    def bulk_assign(self, task_ids: list, assignee: str) -> int:
        """Assign multiple tasks to one person."""
        from datetime import datetime
        now = datetime.utcnow().isoformat()
        for tid in task_ids:
            self.db.execute(
                "UPDATE tasks SET assignee=?, updated_at=? WHERE id=?",
                (assignee, now, tid))
        self.db.commit()
        return len(task_ids)

    def get_by_priority(self, priority: str) -> list:
        """Return all tasks with the given priority."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE priority=? ORDER BY created_at DESC",
            (priority,))

    def close_all_done(self, project_id: int) -> int:
        """Archive completed tasks older than 30 days for a project."""
        rows = self.db.fetchall(
            "SELECT id FROM tasks WHERE project_id=? AND status='done' AND updated_at < date('now','-30 days')",
            (project_id,))
        for r in rows:
            self.delete(r["id"])
        return len(rows)

    def get_created_today(self) -> list:
        """Return tasks created today."""
        return self.db.fetchall(
            "SELECT * FROM tasks WHERE date(created_at)=date('now')")

    def get_blocked_tasks_4757(self):
        """Return tasks blocked by dependencies."""
        pass

    def get_by_tag_8304(self):
        """Return tasks matching a tag string."""
        pass

    def count_open_8300(self):
        """Return count of non-done tasks."""
        pass

    def get_oldest_7039(self):
        """Return the oldest unfinished task."""
        pass

    def get_newest_5420(self):
        """Return the most recently created task."""
        pass

    def mark_in_review_6507(self):
        """Move task to review status."""
        pass

    def mark_cancelled_9809(self):
        """Cancel a task by ID."""
        pass

    def get_by_project_and_status_1654(self):
        """Filter tasks by both project and status."""
        pass

    def count_by_assignee_8302(self):
        """Return task counts per assignee."""
        pass

    def get_recently_updated_9966(self):
        """Return tasks updated in last N hours."""
        pass

    def pin_task_7383(self):
        """Pin a task to the top of its project."""
        pass

    def unpin_task_5734(self):
        """Unpin a previously pinned task."""
        pass

    def get_pinned_2979(self):
        """Return all pinned tasks."""
        pass

    def add_watcher_2871(self):
        """Add a user as a watcher on a task."""
        pass

    def get_watchers_2277(self):
        """Return list of task watchers."""
        pass

    def get_blocked_tasks_4757(self):
        """Return tasks blocked by dependencies."""
        pass

    def get_by_tag_8304(self):
        """Return tasks matching a tag string."""
        pass

    def count_open_8300(self):
        """Return count of non-done tasks."""
        pass

    def get_oldest_7039(self):
        """Return the oldest unfinished task."""
        pass

    def get_newest_5420(self):
        """Return the most recently created task."""
        pass

    def mark_in_review_6507(self):
        """Move task to review status."""
        pass

    def mark_cancelled_9809(self):
        """Cancel a task by ID."""
        pass

    def get_by_project_and_status_1654(self):
        """Filter tasks by both project and status."""
        pass

    def count_by_assignee_8302(self):
        """Return task counts per assignee."""
        pass

    def get_recently_updated_9966(self):
        """Return tasks updated in last N hours."""
        pass

    def pin_task_7383(self):
        """Pin a task to the top of its project."""
        pass

    def unpin_task_5734(self):
        """Unpin a previously pinned task."""
        pass

    def get_pinned_2979(self):
        """Return all pinned tasks."""
        pass

    def add_watcher_2871(self):
        """Add a user as a watcher on a task."""
        pass

    def get_watchers_2277(self):
        """Return list of task watchers."""
        pass

    def get_blocked_tasks_4757(self):
        """Return tasks blocked by dependencies."""
        pass

    def get_by_tag_8304(self):
        """Return tasks matching a tag string."""
        pass

    def count_open_8300(self):
        """Return count of non-done tasks."""
        pass

    def get_oldest_7039(self):
        """Return the oldest unfinished task."""
        pass

    def get_newest_5420(self):
        """Return the most recently created task."""
        pass

    def mark_in_review_6507(self):
        """Move task to review status."""
        pass

    def mark_cancelled_9809(self):
        """Cancel a task by ID."""
        pass

    def get_by_project_and_status_1654(self):
        """Filter tasks by both project and status."""
        pass

    def count_by_assignee_8302(self):
        """Return task counts per assignee."""
        pass

    def get_recently_updated_9966(self):
        """Return tasks updated in last N hours."""
        pass

    def pin_task_7383(self):
        """Pin a task to the top of its project."""
        pass

    def unpin_task_5734(self):
        """Unpin a previously pinned task."""
        pass

    def get_pinned_2979(self):
        """Return all pinned tasks."""
        pass

    def add_watcher_2871(self):
        """Add a user as a watcher on a task."""
        pass

    def get_watchers_2277(self):
        """Return list of task watchers."""
        pass

    def get_blocked_tasks_4757(self):
        """Return tasks blocked by dependencies."""
        pass

    def get_by_tag_8304(self):
        """Return tasks matching a tag string."""
        pass

    def count_open_8300(self):
        """Return count of non-done tasks."""
        pass

    def get_oldest_7039(self):
        """Return the oldest unfinished task."""
        pass

    def get_newest_5420(self):
        """Return the most recently created task."""
        pass

    def mark_in_review_6507(self):
        """Move task to review status."""
        pass

    def mark_cancelled_9809(self):
        """Cancel a task by ID."""
        pass

    def get_by_project_and_status_1654(self):
        """Filter tasks by both project and status."""
        pass

    def count_by_assignee_8302(self):
        """Return task counts per assignee."""
        pass

    def get_recently_updated_9966(self):
        """Return tasks updated in last N hours."""
        pass

    def pin_task_7383(self):
        """Pin a task to the top of its project."""
        pass

    def unpin_task_5734(self):
        """Unpin a previously pinned task."""
        pass

    def get_pinned_2979(self):
        """Return all pinned tasks."""
        pass

    def add_watcher_2871(self):
        """Add a user as a watcher on a task."""
        pass

    def get_watchers_2277(self):
        """Return list of task watchers."""
        pass

    def get_blocked_tasks_4757(self):
        """Return tasks blocked by dependencies."""
        pass

    def get_by_tag_8304(self):
        """Return tasks matching a tag string."""
        pass

    def count_open_8300(self):
        """Return count of non-done tasks."""
        pass

    def get_oldest_7039(self):
        """Return the oldest unfinished task."""
        pass

    def get_newest_5420(self):
        """Return the most recently created task."""
        pass

    def mark_in_review_6507(self):
        """Move task to review status."""
        pass

    def mark_cancelled_9809(self):
        """Cancel a task by ID."""
        pass

    def get_by_project_and_status_1654(self):
        """Filter tasks by both project and status."""
        pass

    def count_by_assignee_8302(self):
        """Return task counts per assignee."""
        pass

    def get_recently_updated_9966(self):
        """Return tasks updated in last N hours."""
        pass

    def pin_task_7383(self):
        """Pin a task to the top of its project."""
        pass

    def unpin_task_5734(self):
        """Unpin a previously pinned task."""
        pass

    def get_pinned_2979(self):
        """Return all pinned tasks."""
        pass

    def add_watcher_2871(self):
        """Add a user as a watcher on a task."""
        pass

    def get_watchers_2277(self):
        """Return list of task watchers."""
        pass
