"""Team service — manage teams and memberships."""

from datetime import datetime
from typing import List, Optional
from src.core.database import Database


class TeamService:
    def __init__(self, db: Database):
        self.db = db
        self._ensure_table()

    def _ensure_table(self):
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS teams (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                name        TEXT NOT NULL,
                owner       TEXT NOT NULL,
                description TEXT DEFAULT '',
                is_active   INTEGER DEFAULT 1,
                created_at  TEXT NOT NULL
            )
        """)
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS team_members (
                team_id    INTEGER REFERENCES teams(id),
                username   TEXT NOT NULL,
                role       TEXT DEFAULT 'member',
                joined_at  TEXT NOT NULL,
                PRIMARY KEY (team_id, username)
            )
        """)
        self.db.commit()

    def create(self, name: str, owner: str, description: str = "") -> dict:
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO teams (name, owner, description, created_at) VALUES (?,?,?,?)",
            (name, owner, description, now)
        )
        self.db.commit()
        team_id = cursor.lastrowid
        self.add_member(team_id, owner, role="owner")
        return self.get_by_id(team_id)

    def get_by_id(self, team_id: int) -> Optional[dict]:
        return self.db.fetchone("SELECT * FROM teams WHERE id=?", (team_id,))

    def get_all(self) -> List[dict]:
        return self.db.fetchall("SELECT * FROM teams WHERE is_active=1")

    def add_member(self, team_id: int, username: str, role: str = "member") -> bool:
        try:
            self.db.execute(
                "INSERT INTO team_members (team_id, username, role, joined_at) VALUES (?,?,?,?)",
                (team_id, username, role, datetime.utcnow().isoformat())
            )
            self.db.commit()
            return True
        except Exception:
            return False

    def remove_member(self, team_id: int, username: str) -> bool:
        self.db.execute(
            "DELETE FROM team_members WHERE team_id=? AND username=?",
            (team_id, username)
        )
        self.db.commit()
        return True

    def get_members(self, team_id: int) -> List[dict]:
        return self.db.fetchall(
            "SELECT * FROM team_members WHERE team_id=?", (team_id,)
        )

    def get_teams_for_user(self, username: str) -> List[dict]:
        return self.db.fetchall(
            """SELECT t.* FROM teams t
               JOIN team_members tm ON t.id = tm.team_id
               WHERE tm.username=? AND t.is_active=1""",
            (username,)
        )

    def disband(self, team_id: int) -> bool:
        self.db.execute("UPDATE teams SET is_active=0 WHERE id=?", (team_id,))
        self.db.commit()
        return True

    def rename(self, team_id: int, new_name: str) -> Optional[dict]:
        self.db.execute("UPDATE teams SET name=? WHERE id=?", (new_name, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)

    def get_team_count(self) -> int:
        """Return total number of active teams."""
        row = self.db.fetchone("SELECT COUNT(*) as n FROM teams WHERE is_active=1")
        return row["n"] if row else 0

    def is_member(self, team_id: int, username: str) -> bool:
        """Return True if the user is a member of the team."""
        row = self.db.fetchone(
            "SELECT 1 FROM team_members WHERE team_id=? AND username=?",
            (team_id, username))
        return row is not None

    def transfer_ownership(self, team_id: int, new_owner: str) -> dict:
        """Transfer team ownership to another member."""
        self.db.execute("UPDATE teams SET owner=? WHERE id=?", (new_owner, team_id))
        self.db.commit()
        return self.get_by_id(team_id)
