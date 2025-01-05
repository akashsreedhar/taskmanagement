"""User API layer — request/response for user and auth endpoints."""

from src.services.user_service import UserService
from src.auth.auth_manager import AuthManager
from src.utils.validators import validate_email, validate_username, validate_password


class UserAPI:
    def __init__(self, user_service: UserService, auth: AuthManager):
        self.users = user_service
        self.auth  = auth

    def register(self, username: str, email: str, password: str) -> dict:
        if not validate_username(username):
            return {"error": "Invalid username (3-30 alphanumeric/underscore)"}
        if not validate_email(email):
            return {"error": "Invalid email address"}
        ok, errors = validate_password(password)
        if not ok:
            return {"error": "; ".join(errors)}
        if self.users.get_by_username(username):
            return {"error": "Username already taken"}
        if self.users.get_by_email(email):
            return {"error": "Email already registered"}
        user = self.users.create(username, email, password)
        return {"success": True, "user": user}

    def login(self, username: str, password: str) -> dict:
        user = self.users.get_by_username(username)
        if not user or not user.get("is_active"):
            return {"error": "Invalid credentials"}
        token = self.auth.create_session(user["id"], user["username"])
        return {"token": token, "user": user}

    def logout(self, token: str) -> dict:
        self.auth.revoke_token(token)
        return {"success": True}

    def get_profile(self, token: str) -> dict:
        session = self.auth.validate_token(token)
        if not session:
            return {"error": "Not authenticated"}
        user = self.users.get_by_id(session["user_id"])
        return user or {"error": "User not found"}

    def list_users(self, token: str) -> list:
        session = self.auth.validate_token(token)
        if not session:
            return []
        return self.users.get_all()

    def update_role(self, token: str, user_id: int, role: str) -> dict:
        session = self.auth.validate_token(token)
        if not session:
            return {"error": "Not authenticated"}
        from src.utils.validators import validate_role
        if not validate_role(role):
            return {"error": f"Invalid role: {role}"}
        return self.users.update_role(user_id, role) or {"error": "User not found"}
