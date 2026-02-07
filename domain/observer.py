"""Observer pattern interfaces for event notification system."""
from abc import ABC, abstractmethod
from typing import Any, Dict


class Observer(ABC):
    """Observer interface - objects that want to be notified of events."""
    
    @abstractmethod
    def update(self, event_type: str, data: Dict[str, Any]) -> None:
        """
        Called when the subject notifies observers of an event.
        
        Args:
            event_type: Type of event (e.g., 'expense_created', 'user_added')
            data: Event payload data
        """
        pass


class Subject(ABC):
    """Subject interface - objects that observers can subscribe to."""
    
    @abstractmethod
    def attach(self, observer: Observer) -> None:
        """Register an observer to receive notifications."""
        pass
    
    @abstractmethod
    def detach(self, observer: Observer) -> None:
        """Unregister an observer."""
        pass
    
    @abstractmethod
    def notify(self, event_type: str, data: Dict[str, Any]) -> None:
        """Notify all registered observers of an event."""
        pass
