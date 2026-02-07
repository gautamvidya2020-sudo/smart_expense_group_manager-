from domain.expenses import Expense
from domain.split_strategy import SplitStrategyFactory
from persistence.expense_repo import ExpenseRepository
import logging
from typing import Optional
from services.notification_service import NotificationService

logger = logging.getLogger("expense_app")


class ExpenseService:
    def __init__(self, expense_repo: Optional[ExpenseRepository] = None, notification_service: Optional[NotificationService] = None):
        # Use provided repo or create a new one
        self.repo = expense_repo or ExpenseRepository()
        # Notification service (can be injected for testing)
        self.notification_service = notification_service or NotificationService()

    def create_expense(self, expense_id: int, paid_by: int, group_id: int, amount: float, description: str, date=None):
        """
        Business logic to create a new expense
        """
        expense = Expense(expense_id, paid_by, group_id, amount, description, date)
        self.repo.add_expense(expense)
        logger.info(f"Expense created: {expense}")
        return expense

    def add_expense(self, expense: Expense, strategy_key: str, **kwargs):
        """Convenience wrapper used by the CLI: persist the expense and apply splits."""
        # Persist basic expense record
        self.repo.add_expense(expense)
        
        # Persist payments if multiple payers
        if expense.payments:
            for user_id, amount_paid in expense.payments.items():
                self.repo.add_expense_payment(expense.expense_id, user_id, amount_paid)
        
        # Apply splits (this will persist splits and emit notifications)
        return self.add_expense_split(expense, strategy_key, **kwargs)

    def add_expense_split(self, expense: Expense, strategy_key: str, **kwargs):
        """
        Calculate split using a strategy and persist the splits.
        kwargs can include:
            - members: list of user_ids (for equal split)
            - custom_shares: dict {user_id: share} (for custom split)
            - percentages: dict {user_id: percent} (for percentage split)
        """
        # Attach data needed for the strategy
        if strategy_key == "equal":
            expense.members = kwargs.get("members", [])
        elif strategy_key == "custom":
            expense.custom_shares = kwargs.get("custom_shares", {})
        elif strategy_key == "percentage":
            expense.percentages = kwargs.get("percentages", {})

        # Get strategy object and calculate splits
        strategy = SplitStrategyFactory.get_strategy(strategy_key)
        expense.splits = strategy.split(expense)

        # Persist each split in DB
        for user_id, share in expense.splits.items():
            self.repo.add_expense_split(expense.expense_id, user_id, share)

        logger.info(f"Expense splits saved: {expense.splits}")

        # Emit a notification about the new expense and splits
        try:
            self.notification_service.notify(
                "expense_created",
                {
                    "expense_id": expense.expense_id,
                    "group_id": expense.group_id,
                    "paid_by": expense.paid_by,
                    "amount": expense.amount,
                    "splits": expense.splits,
                },
            )
        except Exception:
            logger.exception("Failed to emit notification for expense %s", expense.expense_id)

        return expense.splits

    def list_expenses(self, group_id=None):
        """
        Retrieve all expenses, optionally filtered by group_id
        """
        return self.repo.list_expenses(group_id)
