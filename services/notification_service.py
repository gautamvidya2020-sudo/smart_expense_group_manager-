"""NotificationService using Observer pattern.

The service acts as a facade over the EventSubject, allowing services
to emit notifications without knowing about the observer implementation.
"""
from typing import Any, Dict
from services.event_subject import EventSubject
from config.logger import setup_logger


class NotificationService:
    """Notification service using Observer pattern."""
    
    def __init__(self, event_subject: EventSubject = None):
        self.logger = setup_logger()
        # Use dependency injection for testability
        self.event_subject = event_subject or EventSubject()
    
    def notify(self, event_type: str, payload: Dict[str, Any]) -> None:
        """
        Emit a notification event to all registered observers.
        
        Args:
            event_type: Type of event (e.g., 'expense_created')
            payload: Event data
        """
        self.logger.info(f"Notification emitted: {event_type} - {payload}")
        # Delegate to the event subject which notifies all observers
        self.event_subject.notify(event_type, payload)
