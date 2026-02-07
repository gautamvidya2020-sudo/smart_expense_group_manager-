"""AsyncTask Observer - enqueues events for background processing."""
from typing import Dict, Any
from domain.observer import Observer
from services.async_tasks import enqueue_notification
import logging

logger = logging.getLogger("expense_app")


class AsyncTaskObserver(Observer):
    """Observer that enqueues events for asynchronous background processing."""
    
    def update(self, event_type: str, data: Dict[str, Any]) -> None:
        """Enqueue the event for background processing."""
        msg = {"type": event_type, "payload": data}
        enqueue_notification(msg)
        logger.debug(f"Event {event_type} enqueued for async processing")
