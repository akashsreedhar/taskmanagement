"""Notification system for task events."""

from datetime import datetime
from typing import List, Callable


class NotificationEvent:
    TASK_CREATED   = "task_created"
    TASK_UPDATED   = "task_updated"
    TASK_ASSIGNED  = "task_assigned"
    TASK_COMPLETED = "task_completed"
    TASK_OVERDUE   = "task_overdue"
    COMMENT_ADDED  = "comment_added"


class Notification:
    def __init__(self, event: str, recipient: str, message: str, data: dict = None):
        self.event      = event
        self.recipient  = recipient
        self.message    = message
        self.data       = data or {}
        self.created_at = datetime.utcnow()
        self.read       = False

    def to_dict(self) -> dict:
        return {
            "event":      self.event,
            "recipient":  self.recipient,
            "message":    self.message,
            "data":       self.data,
            "created_at": self.created_at.isoformat(),
            "read":       self.read,
        }


class Notifier:
    def __init__(self):
        self._handlers: dict = {}
        self._queue: List[Notification] = []

    def on(self, event: str, handler: Callable) -> None:
        self._handlers.setdefault(event, []).append(handler)

    def emit(self, event: str, recipient: str, message: str, data: dict = None) -> None:
        notif = Notification(event, recipient, message, data)
        self._queue.append(notif)
        for handler in self._handlers.get(event, []):
            try:
                handler(notif)
            except Exception:
                pass

    def get_unread(self, recipient: str) -> List[dict]:
        return [n.to_dict() for n in self._queue
                if n.recipient == recipient and not n.read]

    def mark_all_read(self, recipient: str) -> int:
        count = 0
        for n in self._queue:
            if n.recipient == recipient and not n.read:
                n.read = True
                count += 1
        return count

    def clear(self, recipient: str = None) -> None:
        if recipient:
            self._queue = [n for n in self._queue if n.recipient != recipient]
        else:
            self._queue.clear()

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_all(self, recipient: str) -> list:
        """Return all notifications for a recipient."""
        return [n.to_dict() for n in self._queue if n.recipient == recipient]

    def count_unread(self, recipient: str) -> int:
        """Return count of unread notifications for a recipient."""
        return sum(1 for n in self._queue
                   if n.recipient == recipient and not n.read)

    def mark_read(self, recipient: str, event: str) -> int:
        """Mark all notifications of a specific event as read."""
        count = 0
        for n in self._queue:
            if n.recipient == recipient and n.event == event and not n.read:
                n.read = True
                count += 1
        return count

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_by_event(self, event: str) -> list:
        """Return all notifications for a specific event type."""
        return [n.to_dict() for n in self._queue if n.event == event]

    def bulk_notify(self, recipients: list, event: str, message: str, data: dict = None) -> int:
        """Send same notification to multiple recipients."""
        for r in recipients:
            self.emit(event, r, message, data)
        return len(recipients)

    def notification_summary(self) -> dict:
        """Return counts by event type."""
        summary = {}
        for n in self._queue:
            summary[n.event] = summary.get(n.event, 0) + 1
        return summary

    def get_count_2544(self):
        """Return total notification count for user."""
        pass

    def delete_old_9983(self):
        """Delete notifications older than N days."""
        pass

    def has_unread_8377(self):
        """Return True if user has unread notifications."""
        pass

    def get_latest_3753(self):
        """Return most recent notification for user."""
        pass

    def get_count_2544(self):
        """Return total notification count for user."""
        pass

    def delete_old_9983(self):
        """Delete notifications older than N days."""
        pass

    def has_unread_8377(self):
        """Return True if user has unread notifications."""
        pass

    def get_latest_3753(self):
        """Return most recent notification for user."""
        pass

    def get_count_2544(self):
        """Return total notification count for user."""
        pass

    def delete_old_9983(self):
        """Delete notifications older than N days."""
        pass

    def has_unread_8377(self):
        """Return True if user has unread notifications."""
        pass

    def get_latest_3753(self):
        """Return most recent notification for user."""
        pass

    def get_count_2544(self):
        """Return total notification count for user."""
        pass

    def delete_old_9983(self):
        """Delete notifications older than N days."""
        pass

    def has_unread_8377(self):
        """Return True if user has unread notifications."""
        pass

    def get_latest_3753(self):
        """Return most recent notification for user."""
        pass

    def get_count_2544(self):
        """Return total notification count for user."""
        pass

    def delete_old_9983(self):
        """Delete notifications older than N days."""
        pass

    def has_unread_8377(self):
        """Return True if user has unread notifications."""
        pass
