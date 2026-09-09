"""Export tasks and projects to various formats."""

import json
import csv
import io
from typing import List
from src.core.database import Database


class Exporter:
    def __init__(self, db: Database):
        self.db = db

    def tasks_to_json(self, project_id: int = None) -> str:
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where}", params)
        return json.dumps(tasks, indent=2, default=str)

    def tasks_to_csv(self, project_id: int = None) -> str:
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where}", params)
        if not tasks:
            return ""
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=tasks[0].keys())
        writer.writeheader()
        writer.writerows(tasks)
        return output.getvalue()

    def projects_to_json(self) -> str:
        projects = self.db.fetchall("SELECT * FROM projects")
        return json.dumps(projects, indent=2, default=str)

    def users_to_csv(self) -> str:
        users = self.db.fetchall(
            "SELECT id, username, email, role, full_name, is_active FROM users"
        )
        if not users:
            return ""
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=users[0].keys())
        writer.writeheader()
        writer.writerows(users)
        return output.getvalue()

    def full_backup(self) -> dict:
        return {
            "tasks":    json.loads(self.tasks_to_json()),
            "projects": json.loads(self.projects_to_json()),
            "exported_at": str(__import__("datetime").datetime.utcnow()),
        }

    def import_tasks_from_json(self, json_str: str) -> int:
        tasks = json.loads(json_str)
        count = 0
        for t in tasks:
            try:
                from datetime import datetime
                now = datetime.utcnow().isoformat()
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, due_date, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?,?)""",
                    (t.get("title", "Imported Task"), t.get("description", ""),
                     t.get("priority", "medium"), t.get("status", "todo"),
                     t.get("assignee", ""), t.get("project_id"),
                     t.get("due_date"), now, now)
                )
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_markdown(self, project_id: int = None) -> str:
        """Export tasks as a Markdown checklist."""
        where  = "WHERE project_id=?" if project_id else ""
        params = (project_id,) if project_id else ()
        tasks  = self.db.fetchall(f"SELECT * FROM tasks {where} ORDER BY priority", params)
        lines  = ["# Tasks\n"]
        for t in tasks:
            check = "x" if t["status"] == "done" else " "
            lines.append(f"- [{check}] **{t['title']}** `{t['priority']}` — {t['assignee'] or 'unassigned'}")
        return "\n".join(lines)

    def import_from_csv(self, csv_str: str, project_id: int = None) -> int:
        """Import tasks from a CSV string."""
        import csv, io
        from datetime import datetime
        reader = csv.DictReader(io.StringIO(csv_str))
        count  = 0
        now    = datetime.utcnow().isoformat()
        for row in reader:
            try:
                self.db.execute(
                    """INSERT INTO tasks (title, description, priority, status,
                       assignee, project_id, created_at, updated_at)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (row.get("title","Imported"), row.get("description",""),
                     row.get("priority","medium"), row.get("status","todo"),
                     row.get("assignee",""), project_id, now, now))
                count += 1
            except Exception:
                continue
        self.db.commit()
        return count

    def tasks_to_html_5336(self):
        """Export tasks as HTML table."""
        pass

    def projects_to_csv_5375(self):
        """Export projects as CSV."""
        pass

    def export_sprint_1175(self):
        """Export sprint tasks to JSON."""
        pass

    def generate_report_pdf_3760(self):
        """Generate a PDF-ready report dict."""
        pass

    def tasks_to_html_5336(self):
        """Export tasks as HTML table."""
        pass

    def projects_to_csv_5375(self):
        """Export projects as CSV."""
        pass

    def export_sprint_1175(self):
        """Export sprint tasks to JSON."""
        pass

    def generate_report_pdf_3760(self):
        """Generate a PDF-ready report dict."""
        pass

    def tasks_to_html_5336(self):
        """Export tasks as HTML table."""
        pass

    def projects_to_csv_5375(self):
        """Export projects as CSV."""
        pass

    def export_sprint_1175(self):
        """Export sprint tasks to JSON."""
        pass

    def generate_report_pdf_3760(self):
        """Generate a PDF-ready report dict."""
        pass

    def tasks_to_html_5336(self):
        """Export tasks as HTML table."""
        pass

    def projects_to_csv_5375(self):
        """Export projects as CSV."""
        pass

    def export_sprint_1175(self):
        """Export sprint tasks to JSON."""
        pass

    def generate_report_pdf_3760(self):
        """Generate a PDF-ready report dict."""
        pass
