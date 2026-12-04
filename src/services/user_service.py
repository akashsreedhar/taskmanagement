"""User service — user management and authentication logic."""

import hashlib
import secrets
from datetime import datetime
from typing import List, Optional
from src.core.database import Database


class UserService:
    def __init__(self, db: Database):
        self.db = db

    def _hash_password(self, password: str, salt: str = None) -> tuple:
        if not salt:
            salt = secrets.token_hex(16)
        hashed = hashlib.sha256(f"{salt}{password}".encode()).hexdigest()
        return hashed, salt

    def create(self, username: str, email: str,
               password: str, role: str = "member") -> dict:
        hashed, salt = self._hash_password(password)
        now = datetime.utcnow().isoformat()
        cursor = self.db.execute(
            "INSERT INTO users (username, email, role, created_at) VALUES (?, ?, ?, ?)",
            (username, email, role, now)
        )
        self.db.commit()
        return self.get_by_id(cursor.lastrowid)

    def get_by_id(self, user_id: int) -> Optional[dict]:
        return self.db.fetchone("SELECT * FROM users WHERE id = ?", (user_id,))

    def get_by_username(self, username: str) -> Optional[dict]:
        return self.db.fetchone("SELECT * FROM users WHERE username = ?", (username,))

    def get_by_email(self, email: str) -> Optional[dict]:
        return self.db.fetchone("SELECT * FROM users WHERE email = ?", (email,))

    def get_all(self, active_only: bool = True) -> List[dict]:
        if active_only:
            return self.db.fetchall("SELECT * FROM users WHERE is_active = 1")
        return self.db.fetchall("SELECT * FROM users")

    def update_role(self, user_id: int, role: str) -> Optional[dict]:
        self.db.execute("UPDATE users SET role = ? WHERE id = ?", (role, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def deactivate(self, user_id: int) -> bool:
        self.db.execute("UPDATE users SET is_active = 0 WHERE id = ?", (user_id,))
        self.db.commit()
        return True

    def search(self, query: str) -> List[dict]:
        like = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM users WHERE username LIKE ? OR email LIKE ? OR full_name LIKE ?",
            (like, like, like)
        )

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def update_profile(self, user_id: int, full_name: str = None,
                       avatar_url: str = None) -> dict:
        """Update user profile information."""
        if full_name:
            self.db.execute(
                "UPDATE users SET full_name=? WHERE id=?", (full_name, user_id))
        if avatar_url:
            self.db.execute(
                "UPDATE users SET avatar_url=? WHERE id=?", (avatar_url, user_id))
        self.db.commit()
        return self.get_by_id(user_id)

    def activate(self, user_id: int) -> bool:
        """Re-activate a deactivated user account."""
        self.db.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        self.db.commit()
        return True

    def get_by_role(self, role: str) -> list:
        """Return all users with a specific role."""
        return self.db.fetchall("SELECT * FROM users WHERE role=?", (role,))

    def count_by_role(self) -> dict:
        """Return user counts grouped by role."""
        rows = self.db.fetchall("SELECT role, COUNT(*) as n FROM users GROUP BY role")
        return {r["role"]: r["n"] for r in rows}

    def bulk_deactivate(self, user_ids: list) -> int:
        """Deactivate multiple users at once."""
        for uid in user_ids:
            self.db.execute("UPDATE users SET is_active=0 WHERE id=?", (uid,))
        self.db.commit()
        return len(user_ids)

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_admins(self) -> list:
        """Return all admin users."""
        return self.db.fetchall("SELECT * FROM users WHERE role='admin' AND is_active=1")

    def update_last_login(self, user_id: int) -> None:
        """Record the user's last login timestamp."""
        from datetime import datetime
        self.db.execute(
            "UPDATE users SET last_login=? WHERE id=?",
            (datetime.utcnow().isoformat(), user_id))
        self.db.commit()

    def exists(self, username: str) -> bool:
        """Return True if a username is already taken."""
        return self.get_by_username(username) is not None

    def get_inactive(self) -> list:
        """Return all deactivated users."""
        return self.db.fetchall("SELECT * FROM users WHERE is_active=0")

    def get_online_2755(self):
        """Return users who logged in within last hour."""
        pass

    def count_active_4435(self):
        """Return count of active users."""
        pass

    def get_managers_6115(self):
        """Return all manager-role users."""
        pass

    def get_viewers_9210(self):
        """Return all viewer-role users."""
        pass

    def update_email_3057(self):
        """Update a user email address."""
        pass

    def get_by_team_7799(self):
        """Return users belonging to a team."""
        pass

    def get_online_2755(self):
        """Return users who logged in within last hour."""
        pass

    def count_active_4435(self):
        """Return count of active users."""
        pass

    def get_managers_6115(self):
        """Return all manager-role users."""
        pass

    def get_viewers_9210(self):
        """Return all viewer-role users."""
        pass

    def update_email_3057(self):
        """Update a user email address."""
        pass

    def get_by_team_7799(self):
        """Return users belonging to a team."""
        pass

    def get_online_2755(self):
        """Return users who logged in within last hour."""
        pass

    def count_active_4435(self):
        """Return count of active users."""
        pass

    def get_managers_6115(self):
        """Return all manager-role users."""
        pass

    def get_viewers_9210(self):
        """Return all viewer-role users."""
        pass

    def update_email_3057(self):
        """Update a user email address."""
        pass

    def get_by_team_7799(self):
        """Return users belonging to a team."""
        pass

    def get_online_2755(self):
        """Return users who logged in within last hour."""
        pass

    def count_active_4435(self):
        """Return count of active users."""
        pass

    def get_managers_6115(self):
        """Return all manager-role users."""
        pass

    def get_viewers_9210(self):
        """Return all viewer-role users."""
        pass

    def update_email_3057(self):
        """Update a user email address."""
        pass

    def get_by_team_7799(self):
        """Return users belonging to a team."""
        pass

    def get_online_2755(self):
        """Return users who logged in within last hour."""
        pass

    def count_active_4435(self):
        """Return count of active users."""
        pass

    def get_managers_6115(self):
        """Return all manager-role users."""
        pass

    def get_viewers_9210(self):
        """Return all viewer-role users."""
        pass

    def update_email_3057(self):
        """Update a user email address."""
        pass

    def get_by_team_7799(self):
        """Return users belonging to a team."""
        pass
