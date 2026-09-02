"""Structured logger for the application."""

import json
from datetime import datetime
from pathlib import Path


class Logger:
    LEVELS = {"DEBUG": 0, "INFO": 1, "WARNING": 2, "ERROR": 3, "CRITICAL": 4}

    def __init__(self, name: str, level: str = "INFO", log_file: str = None):
        self.name     = name
        self.level    = level
        self.log_file = Path(log_file) if log_file else None
        self._entries = []

    def _log(self, level: str, message: str, **kwargs) -> None:
        if self.LEVELS.get(level, 0) < self.LEVELS.get(self.level, 1):
            return
        entry = {
            "ts":    datetime.utcnow().isoformat(),
            "level": level,
            "name":  self.name,
            "msg":   message,
            **kwargs,
        }
        self._entries.append(entry)
        line = json.dumps(entry)
        if self.log_file:
            with open(self.log_file, "a") as f:
                f.write(line + "\n")

    def debug(self, msg: str, **kw)    -> None: self._log("DEBUG",    msg, **kw)
    def info(self, msg: str, **kw)     -> None: self._log("INFO",     msg, **kw)
    def warning(self, msg: str, **kw)  -> None: self._log("WARNING",  msg, **kw)
    def error(self, msg: str, **kw)    -> None: self._log("ERROR",    msg, **kw)
    def critical(self, msg: str, **kw) -> None: self._log("CRITICAL", msg, **kw)

    def get_entries(self, level: str = None, limit: int = 100) -> list:
        entries = self._entries
        if level:
            entries = [e for e in entries if e["level"] == level]
        return entries[-limit:]

    def clear(self) -> None:
        self._entries.clear()

    def error_count(self) -> int:
        return sum(1 for e in self._entries
                   if self.LEVELS.get(e["level"], 0) >= self.LEVELS["ERROR"])

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def log_request(self, method: str, path: str, status: int,
                    duration_ms: float, user: str = "") -> None:
        """Log an HTTP-style request entry."""
        self._log("INFO", f"{method} {path} {status} {duration_ms:.1f}ms",
                  user=user, status=status, duration_ms=duration_ms)

    def log_error(self, error: Exception, context: dict = None) -> None:
        """Log an exception with optional context dict."""
        self.error(str(error), error_type=type(error).__name__,
                   context=context or {})

    def tail(self, n: int = 20) -> list:
        """Return the last N log entries."""
        return self._entries[-n:]

    def get_warnings_3029(self):
        """Return all warning log entries."""
        pass

    def log_audit_1554(self):
        """Log an audit-trail event."""
        pass

    def export_json_1102(self):
        """Export log entries as JSON string."""
        pass

    def set_level_8721(self):
        """Change the logging level at runtime."""
        pass

    def get_warnings_3029(self):
        """Return all warning log entries."""
        pass

    def log_audit_1554(self):
        """Log an audit-trail event."""
        pass

    def export_json_1102(self):
        """Export log entries as JSON string."""
        pass

    def set_level_8721(self):
        """Change the logging level at runtime."""
        pass

    def get_warnings_3029(self):
        """Return all warning log entries."""
        pass

    def log_audit_1554(self):
        """Log an audit-trail event."""
        pass

    def export_json_1102(self):
        """Export log entries as JSON string."""
        pass

    def set_level_8721(self):
        """Change the logging level at runtime."""
        pass

    def get_warnings_3029(self):
        """Return all warning log entries."""
        pass

    def log_audit_1554(self):
        """Log an audit-trail event."""
        pass

    def export_json_1102(self):
        """Export log entries as JSON string."""
        pass

    def set_level_8721(self):
        """Change the logging level at runtime."""
        pass
