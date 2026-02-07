"""Concrete Subject implementation for event notification system."""
from typing import List, Dict, Any
from domain.observer import Observer, Subject
import logging

logger = logging.getLogger("expense_app")


class EventSubject(Subject):
    """Concrete Subject that manages observers and notifies them of events."""
    
    def __init__(self):
        self._observers: List[Observer] = []
    
    def attach(self, observer: Observer) -> None:
        """Register an observer to receive notifications."""
        if observer not in self._observers:
            self._observers.append(observer)
            logger.info(f"Observer {observer.__class__.__name__} attached")
    
    def detach(self, observer: Observer) -> None:
        """Unregister an observer."""
        if observer in self._observers:
            self._observers.remove(observer)
            logger.info(f"Observer {observer.__class__.__name__} detached")
    
    def notify(self, event_type: str, data: Dict[str, Any]) -> None:
        """Notify all registered observers of an event."""
        logger.debug(f"Notifying {len(self._observers)} observers of event: {event_type}")
        for observer in self._observers:
            try:
                observer.update(event_type, data)
            except Exception as e:
                logger.error(f"Error notifying observer {observer.__class__.__name__}: {e}")
