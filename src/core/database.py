"""Database abstraction layer — SQLite backend for local storage."""

import sqlite3
import json
from pathlib import Path
from typing import Optional, List


class Database:
    def __init__(self, db_path: str = "taskmanagement.db"):
        self.db_path = Path(db_path)
        self._conn: Optional[sqlite3.Connection] = None

    def connect(self) -> None:
        self._conn = sqlite3.connect(str(self.db_path))
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA foreign_keys = ON")

    def disconnect(self) -> None:
        if self._conn:
            self._conn.close()
            self._conn = None

    def execute(self, query: str, params: tuple = ()) -> sqlite3.Cursor:
        if not self._conn:
            self.connect()
        return self._conn.execute(query, params)

    def executemany(self, query: str, params_list: list) -> None:
        if not self._conn:
            self.connect()
        self._conn.executemany(query, params_list)

    def commit(self) -> None:
        if self._conn:
            self._conn.commit()

    def fetchone(self, query: str, params: tuple = ()) -> Optional[dict]:
        row = self.execute(query, params).fetchone()
        return dict(row) if row else None

    def fetchall(self, query: str, params: tuple = ()) -> List[dict]:
        rows = self.execute(query, params).fetchall()
        return [dict(r) for r in rows]

    def initialize_schema(self) -> None:
        """Create all tables if they do not exist."""
        self.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                username   TEXT UNIQUE NOT NULL,
                email      TEXT UNIQUE NOT NULL,
                role       TEXT DEFAULT 'member',
                full_name  TEXT DEFAULT '',
                is_active  INTEGER DEFAULT 1,
                created_at TEXT NOT NULL
            )
        """)
        self.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                name        TEXT NOT NULL,
                description TEXT DEFAULT '',
                owner       TEXT NOT NULL,
                is_archived INTEGER DEFAULT 0,
                color       TEXT DEFAULT '#4A90D9',
                created_at  TEXT NOT NULL
            )
        """)
        self.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                title       TEXT NOT NULL,
                description TEXT DEFAULT '',
                priority    TEXT DEFAULT 'medium',
                status      TEXT DEFAULT 'todo',
                assignee    TEXT DEFAULT '',
                project_id  INTEGER REFERENCES projects(id),
                due_date    TEXT,
                created_at  TEXT NOT NULL,
                updated_at  TEXT NOT NULL
            )
        """)
        self.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id    INTEGER REFERENCES tasks(id),
                author     TEXT NOT NULL,
                content    TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        self.commit()


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def backup(self, backup_path: str) -> bool:
        """Backup the database to another file."""
        import shutil
        try:
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception:
            return False


    def table_exists(self, table_name: str) -> bool:
        """Return True if a table exists in the database."""
        row = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,))
        return row is not None


    def row_count(self, table: str) -> int:
        """Return total row count for a table."""
        row = self.fetchone(f"SELECT COUNT(*) as n FROM {table}")
        return row["n"] if row else 0


    def vacuum(self) -> None:
        """Run VACUUM to compact the database file."""
        self.execute("VACUUM")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()


    def execute_script(self, sql: str) -> None:
        """Execute a multi-statement SQL script."""
        if not self._conn:
            self.connect()
        self._conn.executescript(sql)
        self.commit()


    def get_schema(self) -> list:
        """Return list of table definitions from sqlite_master."""
        return self.fetchall(
            "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name")


    def add_index(self, table: str, column: str) -> None:
        """Create an index on a table column if it does not exist."""
        idx = f"idx_{table}_{column}"
        self.execute(f"CREATE INDEX IF NOT EXISTS {idx} ON {table}({column})")
        self.commit()
