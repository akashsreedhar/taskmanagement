"""Input validation utilities."""

import re
from datetime import datetime
from typing import Optional


def validate_email(email: str) -> bool:
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_username(username: str) -> bool:
    return bool(re.match(r'^[a-zA-Z0-9_]{3,30}$', username))


def validate_priority(priority: str) -> bool:
    return priority in ("low", "medium", "high", "urgent")


def validate_status(status: str) -> bool:
    return status in ("todo", "in_progress", "review", "done", "cancelled")


def validate_date(date_str: str) -> Optional[datetime]:
    formats = ["%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%d/%m/%Y"]
    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    return None


def validate_password(password: str) -> tuple:
    errors = []
    if len(password) < 8:
        errors.append("Password must be at least 8 characters")
    if not re.search(r'[A-Z]', password):
        errors.append("Password must contain an uppercase letter")
    if not re.search(r'[0-9]', password):
        errors.append("Password must contain a digit")
    return len(errors) == 0, errors


def sanitize_string(text: str, max_length: int = 500) -> str:
    return text.strip()[:max_length]


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_color(color: str) -> bool:
    """Validate a hex color string."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3,6}$', color))


def validate_role(role: str) -> bool:
    """Validate a user role string."""
    return role in ("admin", "manager", "member", "viewer")


def validate_url(url: str) -> bool:
    """Validate a URL string."""
    return url.startswith(("http://", "https://"))


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()


def validate_project_name(name: str) -> bool:
    """Validate project name length and characters."""
    return bool(name and 2 <= len(name.strip()) <= 100)


def validate_tag(tag: str) -> bool:
    """Validate a tag string — no spaces, 2-30 chars."""
    import re
    return bool(re.match(r'^[a-zA-Z0-9_-]{2,30}$', tag))


def validate_hex_color(color: str) -> bool:
    """Validate a hex color string with #."""
    import re
    return bool(re.match(r'^#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$', color))


def validate_due_date(date_str: str) -> bool:
    """Return True if date_str is a valid future date."""
    dt = validate_date(date_str)
    if not dt:
        return False
    from datetime import datetime
    return dt > datetime.utcnow()
