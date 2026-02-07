from persistence.db import get_connection
import logging

logger = logging.getLogger("expense_app")

class ExpenseSplitRepository:

    def add_split(self, expense_id: int, user_id: int, share: float):
        """Add a user's share to expense_splits table"""
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO expense_splits (expense_id, user_id, share) VALUES (%s, %s, %s)",
                (expense_id, user_id, share),
            )
            conn.commit()
            logger.info(f"Added split: Expense {expense_id}, User {user_id}, Share {share}")
        except Exception as e:
            logger.error(f"Error adding split: {e}")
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

    def get_expense_with_splits(self, expense_id: int):
        """Fetch expense with splits and user details"""
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT e.expense_id, e.amount, e.description, e.date, e.group_id, e.paid_by, "
                "u.name as paid_by_name "
                "FROM expenses e JOIN users u ON e.paid_by = u.user_id "
                "WHERE e.expense_id=%s",
                (expense_id,),
            )
            expense = cursor.fetchone()

            # Get splits
            cursor.execute(
                "SELECT s.user_id, s.share, u.name "
                "FROM expense_splits s JOIN users u ON s.user_id = u.user_id "
                "WHERE s.expense_id=%s",
                (expense_id,),
            )
            splits = cursor.fetchall()
            if expense is not None:
                expense['splits'] = splits
            return expense or {}
        except Exception as e:
            logger.error(f"Error fetching expense with splits: {e}")
            return {}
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

    def list_group_expenses(self, group_id: int):
        """Fetch all expenses for a group with user details and splits"""
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT e.expense_id, e.amount, e.description, e.date, e.paid_by, u.name as paid_by_name "
                "FROM expenses e JOIN users u ON e.paid_by = u.user_id "
                "WHERE e.group_id=%s",
                (group_id,),
            )
            expenses = cursor.fetchall()

            for exp in expenses:
                cursor.execute(
                    "SELECT s.user_id, s.share, u.name "
                    "FROM expense_splits s JOIN users u ON s.user_id = u.user_id "
                    "WHERE s.expense_id=%s",
                    (exp['expense_id'],),
                )
                exp['splits'] = cursor.fetchall()
            return expenses
        except Exception as e:
            logger.error(f"Error fetching group expenses: {e}")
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
