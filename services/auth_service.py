"""Authentication Service - Handles user registration, login, and password management."""
import bcrypt
import logging
from typing import Optional, Dict
from persistence.user_repo import UserRepository
from services.session_manager import session

logger = logging.getLogger("expense_app")


class AuthService:
    """Service for user authentication and registration."""
    
    def __init__(self, user_repo: Optional[UserRepository] = None):
        self.user_repo = user_repo or UserRepository()
    
    def hash_password(self, password: str) -> str:
        """Hash a password using bcrypt."""
        salt = bcrypt.gensalt(rounds=12)
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verify a password against its hash."""
        try:
            return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))
        except Exception as e:
            logger.error(f"Password verification error: {e}")
            return False
    
    def validate_password(self, password: str) -> tuple[bool, str]:
        """
        Validate password strength.
        Returns (is_valid, error_message)
        """
        if len(password) < 8:
            return False, "Password must be at least 8 characters long"
        if not any(c.isalpha() for c in password):
            return False, "Password must contain at least one letter"
        if not any(c.isdigit() for c in password):
            return False, "Password must contain at least one number"
        return True, ""
    
    def register(self, username: str, email: str, name: str, password: str) -> tuple[bool, str]:
        """
        Register a new user.
        Returns (success, message)
        """
        # Validate password
        is_valid, error_msg = self.validate_password(password)
        if not is_valid:
            return False, error_msg
        
        # Check if username already exists
        existing_user = self.user_repo.get_user_by_username(username)
        if existing_user:
            return False, "Username already exists"
        
        # Check if email already exists
        try:
            # Hash password
            password_hash = self.hash_password(password)
            
            # Create user
            user_id = self.user_repo.create_user_with_auth(username, email, name, password_hash)
            
            if user_id:
                # Auto-login after registration
                session.set_current_user(user_id, username, name)
                logger.info(f"New user registered: {username}")
                return True, f"Registration successful! Welcome, {name}!"
            else:
                return False, "Failed to create user"
        except Exception as e:
            logger.error(f"Registration error: {e}")
            return False, f"Registration failed: {str(e)}"
    
    def login(self, username: str, password: str) -> tuple[bool, str]:
        """
        Authenticate a user and create a session.
        Returns (success, message)
        """
        try:
            # Get user by username
            user = self.user_repo.get_user_by_username(username)
            
            if not user:
                return False, "Invalid username or password"
            
            # Verify password
            if not self.verify_password(password, user['password_hash']):
                return False, "Invalid username or password"
            
            # Update last login
            self.user_repo.update_last_login(user['user_id'])
            
            # Create session
            session.set_current_user(user['user_id'], user['username'], user['name'])
            
            return True, f"Welcome back, {user['name']}!"
        except Exception as e:
            logger.error(f"Login error: {e}")
            return False, f"Login failed: {str(e)}"
    
    def logout(self) -> None:
        """Logout the current user."""
        session.clear_session()
        logger.info("User logged out")
    
    def get_current_user(self) -> Optional[Dict]:
        """Get the currently logged-in user."""
        return session.get_current_user()
    
    def is_authenticated(self) -> bool:
        """Check if a user is currently authenticated."""
        return session.is_authenticated()
