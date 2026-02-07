"""Logging Observer - logs all events to notification log file."""
from typing import Dict, Any
from domain.observer import Observer
from config.logger import setup_notification_logger


class LoggingObserver(Observer):
    """Observer that logs all events to the notification log file."""
    
    def __init__(self):
        self.logger = setup_notification_logger()
    
    def update(self, event_type: str, data: Dict[str, Any]) -> None:
        """Log the event to notifications.log."""
        self.logger.info(f"EVENT: {event_type} | DATA: {data}")
