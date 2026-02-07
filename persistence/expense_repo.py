from persistence.db import get_connection
import logging
from domain.expenses import Expense  # Make sure the import points to the correct Expense class

logger = logging.getLogger("expense_app")

class ExpenseRepository:
    def add_expense(self, expense: Expense):
        """
        Adds a new expense to the 'expenses' table, including date.
        """
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO expenses (expense_id, paid_by, group_id, amount, description, date) "
                "VALUES (%s, %s, %s, %s, %s, %s)",
                (expense.expense_id, expense.paid_by, expense.group_id, expense.amount, expense.description, expense.date),
            )
            conn.commit()
            logger.info(f"Expense added: {expense}")
        except Exception as e:
            logger.error(f"Error adding expense: {e}")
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

    def add_expense_split(self, expense_id: int, user_id: int, share: float):
        """
        Adds a user's share to the 'expense_splits' table.
        """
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
            logger.info(f"Added split for user {user_id} in expense {expense_id}: {share}")
        except Exception as e:
            logger.error(f"Error adding expense split: {e}")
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

    def list_expenses(self, group_id=None):
        """
        List all expenses, optionally filtered by group.
        """
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            if group_id:
                cursor.execute("SELECT * FROM expenses WHERE group_id=%s", (group_id,))
            else:
                cursor.execute("SELECT * FROM expenses")
            return cursor.fetchall()
        except Exception as e:
            logger.error(f"Error listing expenses: {e}")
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

    def list_expenses_by_group(self, group_id: int):
        """
        Return Expense objects for a specific group, including splits per user.
        """
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            # Fetch expenses for the group
            cursor.execute("SELECT * FROM expenses WHERE group_id=%s", (group_id,))
            expenses_data = cursor.fetchall()

            expenses = []
            for row in expenses_data:
                exp = Expense(
                    row["expense_id"],
                    row["paid_by"],
                    row["group_id"],
                    row["amount"],
                    row["description"],
                    row.get("date"),
                )
                # Fetch splits for this expense
                cursor.execute(
                    "SELECT user_id, share FROM expense_splits WHERE expense_id=%s",
                    (row["expense_id"],),
                )
                splits = cursor.fetchall()
                exp.splits = {s["user_id"]: s["share"] for s in splits}
                
                # Fetch payments for this expense (multiple payers support)
                cursor.execute(
                    "SELECT user_id, amount_paid FROM expense_payments WHERE expense_id=%s",
                    (row["expense_id"],),
                )
                payments = cursor.fetchall()
                exp.payments = {p["user_id"]: p["amount_paid"] for p in payments}
                
                expenses.append(exp)

            return expenses
        except Exception as e:
            logger.error(f"Error listing expenses by group: {e}")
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

    def add_expense_payment(self, expense_id: int, user_id: int, amount_paid: float):
        """Add a payment record for an expense (multiple payers support)."""
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO expense_payments (expense_id, user_id, amount_paid) VALUES (%s, %s, %s)",
                (expense_id, user_id, amount_paid),
            )
            conn.commit()
            logger.info(f"Added payment for user {user_id} in expense {expense_id}: {amount_paid}")
        except Exception as e:
            logger.error(f"Error adding expense payment: {e}")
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
