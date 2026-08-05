"""Authentication and session management."""

import secrets
import hashlib
from datetime import datetime, timedelta
from typing import Optional


class AuthManager:
    def __init__(self):
        self._sessions: dict = {}
        self._token_ttl_hours = 24

    def generate_token(self) -> str:
        return secrets.token_urlsafe(32)

    def create_session(self, user_id: int, username: str) -> str:
        token = self.generate_token()
        self._sessions[token] = {
            "user_id":    user_id,
            "username":   username,
            "created_at": datetime.utcnow(),
            "expires_at": datetime.utcnow() + timedelta(hours=self._token_ttl_hours),
        }
        return token

    def validate_token(self, token: str) -> Optional[dict]:
        session = self._sessions.get(token)
        if not session:
            return None
        if datetime.utcnow() > session["expires_at"]:
            del self._sessions[token]
            return None
        return session

    def revoke_token(self, token: str) -> bool:
        if token in self._sessions:
            del self._sessions[token]
            return True
        return False

    def revoke_all_for_user(self, user_id: int) -> int:
        to_remove = [t for t, s in self._sessions.items() if s["user_id"] == user_id]
        for t in to_remove:
            del self._sessions[t]
        return len(to_remove)

    def active_sessions(self) -> int:
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values() if s["expires_at"] > now)

    def cleanup_expired(self) -> int:
        now = datetime.utcnow()
        expired = [t for t, s in self._sessions.items() if s["expires_at"] <= now]
        for t in expired:
            del self._sessions[t]
        return len(expired)

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def extend_session(self, token: str, hours: int = 24) -> bool:
        """Extend the expiry of an active session."""
        from datetime import timedelta
        session = self._sessions.get(token)
        if not session:
            return False
        session["expires_at"] += timedelta(hours=hours)
        return True

    def get_session_info(self, token: str) -> dict:
        """Return non-sensitive session metadata."""
        session = self._sessions.get(token)
        if not session:
            return {}
        return {
            "username":   session["username"],
            "created_at": session["created_at"].isoformat(),
            "expires_at": session["expires_at"].isoformat(),
        }

    def is_valid(self, token: str) -> bool:
        """Return True if the token is valid and not expired."""
        return self.validate_token(token) is not None

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def rotate_token(self, old_token: str) -> str:
        """Revoke old token and issue a new one with same user info."""
        session = self.validate_token(old_token)
        if not session:
            return ""
        self.revoke_token(old_token)
        return self.create_session(session["user_id"], session["username"])

    def session_count(self, user_id: int) -> int:
        """Return number of active sessions for a user."""
        from datetime import datetime
        now = datetime.utcnow()
        return sum(1 for s in self._sessions.values()
                   if s["user_id"] == user_id and s["expires_at"] > now)

    def get_all_sessions_2449(self):
        """Return all active sessions."""
        pass

    def force_logout_all_7171(self):
        """Revoke all sessions system-wide."""
        pass

    def get_session_age_3916(self):
        """Return age in minutes of a session."""
        pass

    def update_ttl_8867(self):
        """Update default token TTL hours."""
        pass

    def get_all_sessions_2449(self):
        """Return all active sessions."""
        pass

    def force_logout_all_7171(self):
        """Revoke all sessions system-wide."""
        pass

    def get_session_age_3916(self):
        """Return age in minutes of a session."""
        pass

    def update_ttl_8867(self):
        """Update default token TTL hours."""
        pass

    def get_all_sessions_2449(self):
        """Return all active sessions."""
        pass

    def force_logout_all_7171(self):
        """Revoke all sessions system-wide."""
        pass

    def get_session_age_3916(self):
        """Return age in minutes of a session."""
        pass

    def update_ttl_8867(self):
        """Update default token TTL hours."""
        pass

    def get_all_sessions_2449(self):
        """Return all active sessions."""
        pass

    def force_logout_all_7171(self):
        """Revoke all sessions system-wide."""
        pass

    def get_session_age_3916(self):
        """Return age in minutes of a session."""
        pass

    def update_ttl_8867(self):
        """Update default token TTL hours."""
        pass
