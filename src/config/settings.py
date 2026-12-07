"""Application settings and configuration management."""

import os
from pathlib import Path


class Settings:
    # Database
    DB_PATH          = os.environ.get("TM_DB_PATH", "taskmanagement.db")
    DB_BACKUP_PATH   = os.environ.get("TM_DB_BACKUP", "taskmanagement.bak.db")

    # Auth
    TOKEN_TTL_HOURS  = int(os.environ.get("TM_TOKEN_TTL", "24"))
    SECRET_KEY       = os.environ.get("TM_SECRET_KEY", "change-me-in-production")

    # Rate limiting
    RATE_LIMIT       = int(os.environ.get("TM_RATE_LIMIT", "100"))
    RATE_WINDOW      = int(os.environ.get("TM_RATE_WINDOW", "60"))

    # Cache
    CACHE_TTL        = int(os.environ.get("TM_CACHE_TTL", "300"))

    # Pagination
    DEFAULT_PAGE_SIZE = int(os.environ.get("TM_PAGE_SIZE", "20"))
    MAX_PAGE_SIZE     = int(os.environ.get("TM_MAX_PAGE_SIZE", "100"))

    # Notifications
    NOTIFY_ON_ASSIGN  = os.environ.get("TM_NOTIFY_ASSIGN", "true").lower() == "true"
    NOTIFY_ON_DUE     = os.environ.get("TM_NOTIFY_DUE", "true").lower() == "true"

    # Scheduler
    OVERDUE_CHECK_INTERVAL = int(os.environ.get("TM_OVERDUE_INTERVAL", "3600"))

    # App
    APP_NAME         = "TaskManagement"
    APP_VERSION      = "2.0.0"
    DEBUG            = os.environ.get("TM_DEBUG", "false").lower() == "true"
    LOG_LEVEL        = os.environ.get("TM_LOG_LEVEL", "INFO")

    @classmethod
    def as_dict(cls) -> dict:
        return {k: v for k, v in vars(cls).items()
                if not k.startswith("_") and not callable(v)}

    @classmethod
    def validate(cls) -> list:
        errors = []
        if cls.SECRET_KEY == "change-me-in-production":
            errors.append("SECRET_KEY is not set — use TM_SECRET_KEY env var")
        if cls.TOKEN_TTL_HOURS < 1:
            errors.append("TOKEN_TTL_HOURS must be at least 1")
        return errors


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")


    # Feature flags
    FEATURE_SPRINTS      = os.environ.get("TM_FEATURE_SPRINTS", "true").lower() == "true"
    FEATURE_MILESTONES   = os.environ.get("TM_FEATURE_MILESTONES", "true").lower() == "true"
    FEATURE_LABELS       = os.environ.get("TM_FEATURE_LABELS", "true").lower() == "true"
    FEATURE_TEAMS        = os.environ.get("TM_FEATURE_TEAMS", "true").lower() == "true"


    # Email settings
    SMTP_HOST   = os.environ.get("TM_SMTP_HOST", "")
    SMTP_PORT   = int(os.environ.get("TM_SMTP_PORT", "587"))
    SMTP_USER   = os.environ.get("TM_SMTP_USER", "")
    FROM_EMAIL  = os.environ.get("TM_FROM_EMAIL", "noreply@taskmanagement.app")
