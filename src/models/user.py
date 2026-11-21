"""User model for task assignment and authentication."""

from datetime import datetime
from typing import List, Optional


class Role:
    ADMIN   = "admin"
    MANAGER = "manager"
    MEMBER  = "member"
    VIEWER  = "viewer"


class User:
    def __init__(self, username: str, email: str, role: str = Role.MEMBER):
        self.id         = None
        self.username   = username
        self.email      = email
        self.role       = role
        self.full_name  = ""
        self.avatar_url = ""
        self.is_active  = True
        self.created_at = datetime.utcnow()
        self.last_login: Optional[datetime] = None
        self.teams: List[str] = []

    def to_dict(self) -> dict:
        return {
            "id":         self.id,
            "username":   self.username,
            "email":      self.email,
            "role":       self.role,
            "full_name":  self.full_name,
            "is_active":  self.is_active,
            "created_at": self.created_at.isoformat(),
        }

    def __repr__(self):
        return f"User(username={self.username!r}, role={self.role})"


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def has_permission(self, action: str) -> bool:
        """Check if user role permits an action."""
        permissions = {
            "admin":   ["read", "write", "delete", "manage"],
            "manager": ["read", "write", "manage"],
            "member":  ["read", "write"],
            "viewer":  ["read"],
        }
        return action in permissions.get(self.role, [])


    def display_name(self) -> str:
        """Return full name if set, otherwise username."""
        return self.full_name if self.full_name else self.username


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"


    def initials(self) -> str:
        """Return 1-2 character initials from full name or username."""
        name = self.full_name or self.username
        parts = name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[-1][0]).upper()
        return name[:2].upper()


    def is_admin(self) -> bool:
        """Return True if user has admin role."""
        return self.role == "admin"
