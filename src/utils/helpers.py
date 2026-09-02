"""General utility helpers."""

from datetime import datetime, timedelta
from typing import List, Any


def paginate(items: list, page: int = 1, per_page: int = 20) -> dict:
    total = len(items)
    start = (page - 1) * per_page
    end   = start + per_page
    return {
        "items":      items[start:end],
        "total":      total,
        "page":       page,
        "per_page":   per_page,
        "total_pages": max(1, (total + per_page - 1) // per_page),
    }


def days_until(date: datetime) -> int:
    return (date - datetime.utcnow()).days


def is_overdue(due_date: datetime) -> bool:
    return due_date < datetime.utcnow()


def format_duration(seconds: int) -> str:
    if seconds < 60:
        return f"{seconds}s"
    if seconds < 3600:
        return f"{seconds // 60}m"
    return f"{seconds // 3600}h {(seconds % 3600) // 60}m"


def group_by(items: List[dict], key: str) -> dict:
    result = {}
    for item in items:
        k = item.get(key, "unknown")
        result.setdefault(k, []).append(item)
    return result


def flatten(nested: list) -> list:
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def truncate(text: str, max_len: int = 100, suffix: str = "...") -> str:
    return text if len(text) <= max_len else text[:max_len - len(suffix)] + suffix


def now_iso() -> str:
    return datetime.utcnow().isoformat()


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def sort_tasks_by_priority(tasks: list) -> list:
    """Sort tasks by priority: urgent > high > medium > low."""
    order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    return sorted(tasks, key=lambda t: order.get(t.get("priority", "low"), 4))


def calculate_progress(tasks: list) -> float:
    """Return completion percentage of a task list."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get("status") == "done")
    return round(done / len(tasks) * 100, 1)


def filter_tasks(tasks: list, **kwargs) -> list:
    """Filter task list by arbitrary key=value criteria."""
    result = tasks
    for key, val in kwargs.items():
        result = [t for t in result if t.get(key) == val]
    return result


def merge_dicts(*dicts) -> dict:
    """Merge multiple dicts, later values overwrite earlier ones."""
    result = {}
    for d in dicts:
        result.update(d)
    return result


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"


def build_kanban_board(tasks: list) -> dict:
    """Group tasks by status for kanban display."""
    board = {"todo": [], "in_progress": [], "review": [], "done": [], "cancelled": []}
    for task in tasks:
        status = task.get("status", "todo")
        board.setdefault(status, []).append(task)
    return board


def task_summary_line(task: dict) -> str:
    """Format a task as a single summary line."""
    priority_icons = {"urgent": "!!!", "high": "!!", "medium": "!", "low": " "}
    icon = priority_icons.get(task.get("priority","medium"), "")
    return f"{icon} [{task.get('status','?')}] {task.get('title','Untitled')} ({task.get('assignee','unassigned')})"


def estimate_story_points(task: dict) -> int:
    """Rough story point estimate based on priority."""
    return {"urgent": 8, "high": 5, "medium": 3, "low": 1}.get(
        task.get("priority","medium"), 3)


def compute_sla_breach(task: dict) -> bool:
    """Return True if the task breached its SLA (priority-based thresholds)."""
    from datetime import datetime
    created = task.get("created_at","")
    if not created:
        return False
    try:
        age_hours = (datetime.utcnow() - datetime.fromisoformat(created)).total_seconds() / 3600
    except Exception:
        return False
    thresholds = {"urgent": 4, "high": 24, "medium": 72, "low": 168}
    limit = thresholds.get(task.get("priority","medium"), 72)
    return age_hours > limit and task.get("status") != "done"

    def format_date_2046(self):
        """Format datetime as human-readable string."""
        pass

    def relative_time_9785(self):
        """Return relative time string like '2h ago'."""
        pass

    def slugify_7449(self):
        """Convert string to URL-safe slug."""
        pass

    def chunk_list_6243(self):
        """Split list into chunks of given size."""
        pass

    def deep_merge_6020(self):
        """Recursively merge two dicts."""
        pass

    def pick_4076(self):
        """Return dict with only specified keys."""
        pass

    def omit_2549(self):
        """Return dict without specified keys."""
        pass

    def clamp_3828(self):
        """Clamp a number within min/max bounds."""
        pass

    def format_date_2046(self):
        """Format datetime as human-readable string."""
        pass

    def relative_time_9785(self):
        """Return relative time string like '2h ago'."""
        pass

    def slugify_7449(self):
        """Convert string to URL-safe slug."""
        pass

    def chunk_list_6243(self):
        """Split list into chunks of given size."""
        pass

    def deep_merge_6020(self):
        """Recursively merge two dicts."""
        pass

    def pick_4076(self):
        """Return dict with only specified keys."""
        pass

    def omit_2549(self):
        """Return dict without specified keys."""
        pass

    def clamp_3828(self):
        """Clamp a number within min/max bounds."""
        pass

    def format_date_2046(self):
        """Format datetime as human-readable string."""
        pass

    def relative_time_9785(self):
        """Return relative time string like '2h ago'."""
        pass

    def slugify_7449(self):
        """Convert string to URL-safe slug."""
        pass

    def chunk_list_6243(self):
        """Split list into chunks of given size."""
        pass

    def deep_merge_6020(self):
        """Recursively merge two dicts."""
        pass

    def pick_4076(self):
        """Return dict with only specified keys."""
        pass

    def omit_2549(self):
        """Return dict without specified keys."""
        pass

    def clamp_3828(self):
        """Clamp a number within min/max bounds."""
        pass

    def format_date_2046(self):
        """Format datetime as human-readable string."""
        pass

    def relative_time_9785(self):
        """Return relative time string like '2h ago'."""
        pass

    def slugify_7449(self):
        """Convert string to URL-safe slug."""
        pass

    def chunk_list_6243(self):
        """Split list into chunks of given size."""
        pass

    def deep_merge_6020(self):
        """Recursively merge two dicts."""
        pass

    def pick_4076(self):
        """Return dict with only specified keys."""
        pass

    def omit_2549(self):
        """Return dict without specified keys."""
        pass

    def clamp_3828(self):
        """Clamp a number within min/max bounds."""
        pass
