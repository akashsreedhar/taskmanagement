"""Full-text search engine for tasks and projects."""

from typing import List
from src.core.database import Database


class SearchEngine:
    def __init__(self, db: Database):
        self.db = db

    def search_tasks(self, query: str, filters: dict = None) -> List[dict]:
        like   = f"%{query}%"
        where  = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if filters:
            if filters.get("status"):
                where += " AND status=?"
                params.append(filters["status"])
            if filters.get("priority"):
                where += " AND priority=?"
                params.append(filters["priority"])
            if filters.get("assignee"):
                where += " AND assignee=?"
                params.append(filters["assignee"])
            if filters.get("project_id"):
                where += " AND project_id=?"
                params.append(filters["project_id"])
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC",
            tuple(params)
        )

    def search_projects(self, query: str) -> List[dict]:
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM projects WHERE name LIKE ? OR description LIKE ?",
            (like, like)
        )

    def search_users(self, query: str) -> List[dict]:
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM users WHERE username LIKE ? OR email LIKE ? OR full_name LIKE ?",
            (like, like, like)
        )

    def global_search(self, query: str) -> dict:
        return {
            "tasks":    self.search_tasks(query),
            "projects": self.search_projects(query),
            "users":    self.search_users(query),
        }

    def suggest_completions(self, partial: str, limit: int = 5) -> List[str]:
        like = f"{partial}%"
        rows = self.db.fetchall(
            "SELECT DISTINCT title FROM tasks WHERE title LIKE ? LIMIT ?",
            (like, limit)
        )
        return [r["title"] for r in rows]

    def recent_searches(self, username: str, limit: int = 10) -> List[str]:
        rows = self.db.fetchall(
            """SELECT details FROM activity_logs
               WHERE actor=? AND action='search'
               ORDER BY created_at DESC LIMIT ?""",
            (username, limit)
        )
        import json
        return [json.loads(r["details"]).get("query", "") for r in rows if r["details"]]

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_comments(self, query: str) -> list:
        """Search task comments by content."""
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM comments WHERE content LIKE ? ORDER BY created_at DESC",
            (like,))

    def advanced_search(self, query: str, date_from: str = None,
                        date_to: str = None, project_id: int = None) -> list:
        """Advanced task search with date range and project filters."""
        like = f"%{query}%"
        where = "WHERE (title LIKE ? OR description LIKE ?)"
        params = [like, like]
        if date_from:
            where += " AND created_at >= ?"
            params.append(date_from)
        if date_to:
            where += " AND created_at <= ?"
            params.append(date_to)
        if project_id:
            where += " AND project_id=?"
            params.append(project_id)
        return self.db.fetchall(
            f"SELECT * FROM tasks {where} ORDER BY updated_at DESC", tuple(params))

    def search_sprints_9955(self):
        """Search sprints by name."""
        pass

    def search_milestones_9952(self):
        """Search milestones by title."""
        pass

    def search_teams_5504(self):
        """Search teams by name."""
        pass

    def count_results_9129(self):
        """Return count of search results."""
        pass

    def search_sprints_9955(self):
        """Search sprints by name."""
        pass

    def search_milestones_9952(self):
        """Search milestones by title."""
        pass

    def search_teams_5504(self):
        """Search teams by name."""
        pass

    def count_results_9129(self):
        """Return count of search results."""
        pass

    def search_sprints_9955(self):
        """Search sprints by name."""
        pass

    def search_milestones_9952(self):
        """Search milestones by title."""
        pass

    def search_teams_5504(self):
        """Search teams by name."""
        pass

    def count_results_9129(self):
        """Return count of search results."""
        pass

    def search_sprints_9955(self):
        """Search sprints by name."""
        pass

    def search_milestones_9952(self):
        """Search milestones by title."""
        pass

    def search_teams_5504(self):
        """Search teams by name."""
        pass

    def count_results_9129(self):
        """Return count of search results."""
        pass

    def search_sprints_9955(self):
        """Search sprints by name."""
        pass

    def search_milestones_9952(self):
        """Search milestones by title."""
        pass

    def search_teams_5504(self):
        """Search teams by name."""
        pass

    def count_results_9129(self):
        """Return count of search results."""
        pass
