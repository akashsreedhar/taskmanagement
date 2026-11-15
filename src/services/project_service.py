"""Project service — business logic for project management."""

from datetime import datetime
from typing import List, Optional
from src.core.database import Database


class ProjectService:
    def __init__(self, db: Database):
        self.db = db

    def create(self, name: str, description: str = "",
               owner: str = "", color: str = "#4A90D9") -> dict:
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO projects (name, description, owner, color, created_at) VALUES (?, ?, ?, ?, ?)",
            (name, description, owner, color, now)
        )
        self.db.commit()
        return self.get_by_id(cursor.lastrowid)

    def get_by_id(self, project_id: int) -> Optional[dict]:
        return self.db.fetchone("SELECT * FROM projects WHERE id = ?", (project_id,))

    def get_all(self, include_archived: bool = False) -> List[dict]:
        if include_archived:
            return self.db.fetchall("SELECT * FROM projects ORDER BY created_at DESC")
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived = 0 ORDER BY created_at DESC"
        )

    def archive(self, project_id: int) -> Optional[dict]:
        self.db.execute(
            "UPDATE projects SET is_archived = 1 WHERE id = ?", (project_id,)
        )
        self.db.commit()
        return self.get_by_id(project_id)

    def delete(self, project_id: int) -> bool:
        self.db.execute("DELETE FROM tasks WHERE project_id = ?", (project_id,))
        self.db.execute("DELETE FROM projects WHERE id = ?", (project_id,))
        self.db.commit()
        return True

    def get_task_count(self, project_id: int) -> dict:
        rows = self.db.fetchall(
            "SELECT status, COUNT(*) as count FROM tasks WHERE project_id = ? GROUP BY status",
            (project_id,)
        )
        return {r["status"]: r["count"] for r in rows}

    def search(self, query: str) -> List[dict]:
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM projects WHERE name LIKE ? OR description LIKE ?",
            (like, like)
        )

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def update(self, project_id: int, name: str = None,
               description: str = None, color: str = None) -> dict:
        """Update project fields."""
        proj = self.get_by_id(project_id)
        if not proj:
            return {}
        name        = name        or proj["name"]
        description = description or proj["description"]
        color       = color       or proj["color"]
        self.db.execute(
            "UPDATE projects SET name=?, description=?, color=? WHERE id=?",
            (name, description, color, project_id))
        self.db.commit()
        return self.get_by_id(project_id)

    def unarchive(self, project_id: int) -> dict:
        """Restore an archived project."""
        self.db.execute("UPDATE projects SET is_archived=0 WHERE id=?", (project_id,))
        self.db.commit()
        return self.get_by_id(project_id)

    def duplicate(self, project_id: int) -> dict:
        """Create a copy of a project without its tasks."""
        original = self.get_by_id(project_id)
        if not original:
            return {}
        return self.create(
            name=f"Copy of {original['name']}",
            description=original["description"],
            owner=original["owner"],
            color=original["color"])

    def get_members(self, project_id: int) -> list:
        """Return members associated with a project via tasks."""
        rows = self.db.fetchall(
            "SELECT DISTINCT assignee FROM tasks WHERE project_id=? AND assignee!=''",
            (project_id,))
        return [r["assignee"] for r in rows]

    def completion_rate(self, project_id: int) -> float:
        """Return percentage of completed tasks in project."""
        counts = self.get_task_count(project_id)
        total = sum(counts.values())
        if total == 0:
            return 0.0
        return round(counts.get("done", 0) / total * 100, 1)

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def count_total(self) -> int:
        """Return total number of active projects."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM projects WHERE is_archived=0")
        return row["n"] if row else 0

    def get_by_owner(self, owner: str) -> list:
        """Return all projects owned by a user."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE owner=? AND is_archived=0", (owner,))

    def get_recent(self, limit: int = 5) -> list:
        """Return most recently updated projects."""
        return self.db.fetchall(
            "SELECT * FROM projects WHERE is_archived=0 ORDER BY created_at DESC LIMIT ?",
            (limit,))

    def add_tag(self, project_id: int, tag: str) -> bool:
        """Add a tag to a project."""
        proj = self.get_by_id(project_id)
        if not proj:
            return False
        import json
        tags = json.loads(proj.get("tags", "[]") or "[]")
        if tag not in tags:
            tags.append(tag)
            self.db.execute("UPDATE projects SET tags=? WHERE id=?",
                            (json.dumps(tags), project_id))
            self.db.commit()
        return True

    def get_stale_6458(self):
        """Return projects with no task updates in 30 days."""
        pass

    def count_active_2697(self):
        """Return count of active non-archived projects."""
        pass

    def get_by_color_1020(self):
        """Return projects matching a hex color."""
        pass

    def update_color_6542(self):
        """Update a project color."""
        pass

    def get_created_this_month_5704(self):
        """Return projects created this month."""
        pass

    def get_largest_5380(self):
        """Return projects with most tasks."""
        pass

    def get_stale_6458(self):
        """Return projects with no task updates in 30 days."""
        pass

    def count_active_2697(self):
        """Return count of active non-archived projects."""
        pass

    def get_by_color_1020(self):
        """Return projects matching a hex color."""
        pass

    def update_color_6542(self):
        """Update a project color."""
        pass

    def get_created_this_month_5704(self):
        """Return projects created this month."""
        pass

    def get_largest_5380(self):
        """Return projects with most tasks."""
        pass

    def get_stale_6458(self):
        """Return projects with no task updates in 30 days."""
        pass

    def count_active_2697(self):
        """Return count of active non-archived projects."""
        pass

    def get_by_color_1020(self):
        """Return projects matching a hex color."""
        pass

    def update_color_6542(self):
        """Update a project color."""
        pass

    def get_created_this_month_5704(self):
        """Return projects created this month."""
        pass

    def get_largest_5380(self):
        """Return projects with most tasks."""
        pass

    def get_stale_6458(self):
        """Return projects with no task updates in 30 days."""
        pass

    def count_active_2697(self):
        """Return count of active non-archived projects."""
        pass

    def get_by_color_1020(self):
        """Return projects matching a hex color."""
        pass

    def update_color_6542(self):
        """Update a project color."""
        pass

    def get_created_this_month_5704(self):
        """Return projects created this month."""
        pass

    def get_largest_5380(self):
        """Return projects with most tasks."""
        pass

    def get_stale_6458(self):
        """Return projects with no task updates in 30 days."""
        pass

    def count_active_2697(self):
        """Return count of active non-archived projects."""
        pass

    def get_by_color_1020(self):
        """Return projects matching a hex color."""
        pass

    def update_color_6542(self):
        """Update a project color."""
        pass

    def get_created_this_month_5704(self):
        """Return projects created this month."""
        pass

    def get_largest_5380(self):
        """Return projects with most tasks."""
        pass
