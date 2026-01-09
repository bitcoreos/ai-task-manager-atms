from typing import Callable, List, Dict
import logging

logger = logging.getLogger(__name__)

class SignalSystem:
    def __init__(self):
        self._handlers: Dict[str, List[Callable]] = {
            "on_task_created": [],
            "on_task_completed": [],
            "on_priority_escalated": []
        }

    def connect(self, event: str, handler: Callable):
        if event in self._handlers:
            self._handlers[event].append(handler)
        else:
            logger.warning(f"Event {event} not recognized.")

    def emit(self, event: str, *args, **kwargs):
        if event in self._handlers:
            for handler in self._handlers[event]:
                try:
                    handler(*args, **kwargs)
                except Exception as e:
                    logger.error(f"Error in handler {handler} for event {event}: {e}")

signals = SignalSystem()

# Example handlers
def log_task_creation(task):
    print(f"[SIGNAL] Task Created: {task.title} (ID: {task.id})")

def log_task_completion(task):
    print(f"[SIGNAL] Task Completed: {task.title} (ID: {task.id})")

signals.connect("on_task_created", log_task_creation)
signals.connect("on_task_completed", log_task_completion)
