"""Session Manager - Tracks the currently logged-in user."""
from typing import Optional, Dict
import logging

logger = logging.getLogger("expense_app")


class SessionManager:
    """Singleton session manager to track the current logged-in user."""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._current_user = None
        return cls._instance
    
    def set_current_user(self, user_id: int, username: str, name: str) -> None:
        """Set the current logged-in user."""
        self._current_user = {
            "user_id": user_id,
            "username": username,
            "name": name
        }
        logger.info(f"User logged in: {username} (ID: {user_id})")
    
    def get_current_user(self) -> Optional[Dict]:
        """Get the current logged-in user info."""
        return self._current_user
    
    def get_current_user_id(self) -> Optional[int]:
        """Get the current user's ID."""
        return self._current_user["user_id"] if self._current_user else None
    
    def get_current_username(self) -> Optional[str]:
        """Get the current user's username."""
        return self._current_user["username"] if self._current_user else None
    
    def is_authenticated(self) -> bool:
        """Check if a user is currently logged in."""
        return self._current_user is not None
    
    def clear_session(self) -> None:
        """Clear the current session (logout)."""
        if self._current_user:
            logger.info(f"User logged out: {self._current_user['username']}")
        self._current_user = None


# Global singleton instance
session = SessionManager()
