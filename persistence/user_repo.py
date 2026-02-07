from persistence.db import get_connection
import logging
from domain.user import User

logger = logging.getLogger("expense_app")

class UserRepository:
    def create_user(self, user: User):
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (user_id, name, email) VALUES (%s, %s, %s)",
                (user.user_id, user.name, user.email),
            )
            conn.commit()
            logger.info(f"User created: {user}")
        except Exception as e:
            logger.error(f"Failed to create user: {e}")
            raise
        finally:
            if cursor is not None:
                try:
                    cursor.close()
                except Exception:
                    pass
            if conn is not None:
                try:
                    conn.close()
                except Exception:
                    pass

    def list_users(self):
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users")
            return cursor.fetchall()
        except Exception as e:
            logger.error(f"Failed to list users: {e}")
            return []
        finally:
            if cursor is not None:
                try:
                    cursor.close()
                except Exception:
                    pass
            if conn is not None:
                try:
                    conn.close()
                except Exception:
                    pass

    def update_user(self, user_id, name=None, email=None):
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            if name:
                cursor.execute("UPDATE users SET name=%s WHERE user_id=%s", (name, user_id))
            if email:
                cursor.execute("UPDATE users SET email=%s WHERE user_id=%s", (email, user_id))
            conn.commit()
            logger.info(f"User {user_id} updated")
        except Exception as e:
            logger.error(f"Error updating user: {e}")
        finally:
            if cursor is not None:
                try:
                    cursor.close()
                except Exception:
                    pass
            if conn is not None:
                try:
                    conn.close()
                except Exception:
                    pass

    def delete_user(self, user_id):
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM users WHERE user_id=%s", (user_id,))
            conn.commit()
            logger.info(f"User {user_id} deleted")
        except Exception as e:
            logger.error(f"Error deleting user: {e}")
            raise
        finally:
            if cursor is not None:
                try:
                    cursor.close()
                except Exception:
                    pass
            if conn is not None:
                try:
                    conn.close()
                except Exception:
                    pass

    
    

    
    def get_user_by_username(self, username):
        """Get user by username."""
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
            user = cursor.fetchone()
            return user
        except Exception as e:
            logger.error(f"Error getting user by username: {e}")
            return None
        finally:
            if cursor is not None:
                try:
                    cursor.close()
                except Exception:
                    pass
            if conn is not None:
                try:
                    conn.close()
                except Exception:
                    pass
    
    def create_user_with_auth(self, username, email, name, password_hash):
        """Create a new user with authentication credentials."""
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (username, email, name, password_hash) VALUES (%s, %s, %s, %s)",
                (username, email, name, password_hash)
            )
            conn.commit()
            user_id = cursor.lastrowid
            logger.info(f"User created with auth: {username} ({email})")
            return user_id
        except Exception as e:
            logger.error(f"Error creating user with auth: {e}")
            raise
        finally:
            if cursor is not None:
                try:
                    cursor.close()
                except Exception:
                    pass
            if conn is not None:
                try:
                    conn.close()
                except Exception:
                    pass
    
    def update_last_login(self, user_id):
        """Update the last login timestamp for a user."""
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE users SET last_login=CURRENT_TIMESTAMP WHERE user_id=%s",
                (user_id,)
            )
            conn.commit()
            logger.info(f"Updated last login for user {user_id}")
        except Exception as e:
            logger.error(f"Error updating last login: {e}")
        finally:
            if cursor is not None:
                try:
                    cursor.close()
                except Exception:
                    pass
            if conn is not None:
                try:
                    conn.close()
                except Exception:
                    pass
