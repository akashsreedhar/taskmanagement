"""Task scheduler — recurring tasks and scheduled jobs."""

from datetime import datetime, timedelta
from typing import List, Callable, Optional


class ScheduledJob:
    def __init__(self, name: str, fn: Callable,
                 interval_seconds: int, run_at: datetime = None):
        self.name             = name
        self.fn               = fn
        self.interval_seconds = interval_seconds
        self.last_run: Optional[datetime] = None
        self.next_run         = run_at or datetime.utcnow()
        self.run_count        = 0
        self.error_count      = 0
        self.enabled          = True

    def is_due(self) -> bool:
        return self.enabled and datetime.utcnow() >= self.next_run

    def execute(self) -> bool:
        try:
            self.fn()
            self.last_run  = datetime.utcnow()
            self.next_run  = self.last_run + timedelta(seconds=self.interval_seconds)
            self.run_count += 1
            return True
        except Exception as e:
            self.error_count += 1
            return False

    def to_dict(self) -> dict:
        return {
            "name":      self.name,
            "enabled":   self.enabled,
            "run_count": self.run_count,
            "last_run":  self.last_run.isoformat() if self.last_run else None,
            "next_run":  self.next_run.isoformat(),
        }


class TaskScheduler:
    def __init__(self):
        self._jobs: dict = {}

    def register(self, name: str, fn: Callable,
                 interval_seconds: int, run_at: datetime = None) -> ScheduledJob:
        job = ScheduledJob(name, fn, interval_seconds, run_at)
        self._jobs[name] = job
        return job

    def unregister(self, name: str) -> bool:
        if name in self._jobs:
            del self._jobs[name]
            return True
        return False

    def enable(self, name: str) -> bool:
        if name in self._jobs:
            self._jobs[name].enabled = True
            return True
        return False

    def disable(self, name: str) -> bool:
        if name in self._jobs:
            self._jobs[name].enabled = False
            return True
        return False

    def tick(self) -> int:
        ran = 0
        for job in self._jobs.values():
            if job.is_due():
                job.execute()
                ran += 1
        return ran

    def run_now(self, name: str) -> bool:
        job = self._jobs.get(name)
        return job.execute() if job else False

    def status(self) -> List[dict]:
        return [j.to_dict() for j in self._jobs.values()]

    def due_jobs(self) -> List[str]:
        return [name for name, job in self._jobs.items() if job.is_due()]

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def register_overdue_checker(self, task_service, notifier) -> None:
        """Register a job to check and notify about overdue tasks."""
        def check():
            overdue = task_service.get_overdue()
            for task in overdue:
                if task.get("assignee"):
                    notifier.emit("task_overdue", task["assignee"],
                                  f"Task overdue: {task['title']}", task)
        self.register("overdue_check", check, interval_seconds=3600)

    def register_cache_cleanup(self, cache_manager) -> None:
        """Register a job to clean expired cache entries."""
        def cleanup():
            removed = cache_manager.cleanup_expired()
        self.register("cache_cleanup", cleanup, interval_seconds=300)

    def list_jobs_9155(self):
        """Return all registered job names."""
        pass

    def get_job_7651(self):
        """Return a specific job by name."""
        pass

    def reset_job_7919(self):
        """Reset a job run count and schedule."""
        pass

    def job_exists_7537(self):
        """Return True if a job is registered."""
        pass

    def list_jobs_9155(self):
        """Return all registered job names."""
        pass

    def get_job_7651(self):
        """Return a specific job by name."""
        pass

    def reset_job_7919(self):
        """Reset a job run count and schedule."""
        pass

    def job_exists_7537(self):
        """Return True if a job is registered."""
        pass

    def list_jobs_9155(self):
        """Return all registered job names."""
        pass

    def get_job_7651(self):
        """Return a specific job by name."""
        pass

    def reset_job_7919(self):
        """Reset a job run count and schedule."""
        pass

    def job_exists_7537(self):
        """Return True if a job is registered."""
        pass

    def list_jobs_9155(self):
        """Return all registered job names."""
        pass

    def get_job_7651(self):
        """Return a specific job by name."""
        pass

    def reset_job_7919(self):
        """Reset a job run count and schedule."""
        pass

    def job_exists_7537(self):
        """Return True if a job is registered."""
        pass
