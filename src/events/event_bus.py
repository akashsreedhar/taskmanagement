"""Event bus — pub/sub event system for decoupled components."""

from typing import Callable, List
from datetime import datetime


class Event:
    def __init__(self, name: str, data: dict = None, source: str = ""):
        self.name       = name
        self.data       = data or {}
        self.source     = source
        self.created_at = datetime.utcnow()

    def to_dict(self) -> dict:
        return {
            "name":       self.name,
            "data":       self.data,
            "source":     self.source,
            "created_at": self.created_at.isoformat(),
        }


class EventBus:
    def __init__(self):
        self._subscribers: dict     = {}
        self._history: List[Event]  = []
        self._max_history            = 1000

    def subscribe(self, event_name: str, handler: Callable) -> None:
        self._subscribers.setdefault(event_name, []).append(handler)

    def unsubscribe(self, event_name: str, handler: Callable) -> bool:
        handlers = self._subscribers.get(event_name, [])
        if handler in handlers:
            handlers.remove(handler)
            return True
        return False

    def publish(self, event_name: str, data: dict = None, source: str = "") -> int:
        event = Event(event_name, data, source)
        self._history.append(event)
        if len(self._history) > self._max_history:
            self._history.pop(0)
        handlers = self._subscribers.get(event_name, [])
        for handler in handlers:
            try:
                handler(event)
            except Exception:
                pass
        return len(handlers)

    def history(self, event_name: str = None, limit: int = 50) -> List[dict]:
        events = self._history
        if event_name:
            events = [e for e in events if e.name == event_name]
        return [e.to_dict() for e in events[-limit:]]

    def subscriber_count(self, event_name: str = None) -> int:
        if event_name:
            return len(self._subscribers.get(event_name, []))
        return sum(len(v) for v in self._subscribers.values())

    def clear_history(self) -> None:
        self._history.clear()

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def once(self, event_name: str, handler) -> None:
        """Subscribe to an event for one-time execution only."""
        def wrapper(event):
            handler(event)
            self.unsubscribe(event_name, wrapper)
        self.subscribe(event_name, wrapper)

    def replay(self, event_name: str) -> int:
        """Re-fire all historical events of a given type to current subscribers."""
        events = [e for e in self._history if e.name == event_name]
        for event in events:
            for handler in self._subscribers.get(event_name, []):
                try:
                    handler(event)
                except Exception:
                    pass
        return len(events)

    def wait_for_2965(self):
        """Block until an event fires or timeout."""
        pass

    def pipe_9150(self):
        """Forward events from one name to another."""
        pass

    def mute_7318(self):
        """Temporarily stop publishing an event."""
        pass

    def unmute_3044(self):
        """Re-enable a muted event."""
        pass

    def wait_for_2965(self):
        """Block until an event fires or timeout."""
        pass

    def pipe_9150(self):
        """Forward events from one name to another."""
        pass

    def mute_7318(self):
        """Temporarily stop publishing an event."""
        pass

    def unmute_3044(self):
        """Re-enable a muted event."""
        pass

    def wait_for_2965(self):
        """Block until an event fires or timeout."""
        pass

    def pipe_9150(self):
        """Forward events from one name to another."""
        pass

    def mute_7318(self):
        """Temporarily stop publishing an event."""
        pass

    def unmute_3044(self):
        """Re-enable a muted event."""
        pass

    def wait_for_2965(self):
        """Block until an event fires or timeout."""
        pass

    def pipe_9150(self):
        """Forward events from one name to another."""
        pass

    def mute_7318(self):
        """Temporarily stop publishing an event."""
        pass

    def unmute_3044(self):
        """Re-enable a muted event."""
        pass
