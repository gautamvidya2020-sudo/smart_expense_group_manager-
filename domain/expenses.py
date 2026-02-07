from datetime import datetime
from typing import Dict, Optional


class Expense:
    def __init__(
        self,
        expense_id: int,
        paid_by: int,
        group_id: int,
        amount: float,
        description: str,
        date: Optional[datetime] = None,
    ):
        # Primary attributes
        self.expense_id = expense_id
        self.amount = amount
        self.paid_by = paid_by  # user_id
        self.group_id = group_id
        self.description = description
        self.date = date or datetime.now()

        # Optional inputs used by split strategies
        self.members: list[int] = []
        self.custom_shares: dict = {}
        self.percentages: dict = {}

        # Calculated splits
        self.splits: Dict[int, float] = {}
        
        # Multiple payers support: {user_id: amount_paid}
        self.payments: Dict[int, float] = {}

    def add_split(self, user_id: int, share: float):
        self.splits[user_id] = share

    def __repr__(self):
        return f"Expense({self.expense_id}, {self.amount}, Paid by: {self.paid_by},  Date: {self.date})"