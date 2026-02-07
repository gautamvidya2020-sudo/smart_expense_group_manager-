from persistence.db import get_connection
import logging

logger = logging.getLogger("expense_app")

class GroupRepository:
    def create_group(self, group):
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO `groups` (group_id, name) VALUES (%s, %s)",
                (group.group_id, group.name),
            )
            conn.commit()
            logger.info(f"Group created: {group}")
        except Exception as e:
            logger.error(f"Error creating group: {e}")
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

    def list_groups(self):
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM `groups`")
            return cursor.fetchall()
        except Exception as e:
            logger.error(f"Error listing groups: {e}")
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

    def update_group(self, group_id, name=None):
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            if name:
                cursor.execute("UPDATE `groups` SET name=%s WHERE group_id=%s", (name, group_id))
                conn.commit()
                logger.info(f"Group {group_id} updated")
        except Exception as e:
            logger.error(f"Error updating group: {e}")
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

    def delete_group(self, group_id):
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM `groups` WHERE group_id=%s", (group_id,))
            conn.commit()
            logger.info(f"Group {group_id} deleted")
        except Exception as e:
            logger.error(f"Error deleting group: {e}")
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

    # Membership
    def add_member(self, group_id, user_id):
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO group_members (group_id, user_id) VALUES (%s, %s)",
                (group_id, user_id),
            )
            conn.commit()
            logger.info(f"User {user_id} added to group {group_id}")
        except Exception as e:
            logger.error(f"Error adding member: {e}")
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

    def remove_member(self, group_id, user_id):
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM group_members WHERE group_id=%s AND user_id=%s",
                (group_id, user_id),
            )
            conn.commit()
            logger.info(f"User {user_id} removed from group {group_id}")
        except Exception as e:
            logger.error(f"Error removing member: {e}")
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

    def list_members(self, group_id):
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT u.user_id, u.name, u.email FROM users u "
                "JOIN group_members gm ON u.user_id = gm.user_id "
                "WHERE gm.group_id=%s",
                (group_id,),
            )
            return cursor.fetchall()
        except Exception as e:
            logger.error(f"Error listing members: {e}")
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
