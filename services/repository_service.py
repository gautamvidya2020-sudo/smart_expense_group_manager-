from persistence.user_repo import UserRepository
from persistence.group_repo import GroupRepository
from persistence.expense_repo import ExpenseRepository
from persistence.expense_split_repo import ExpenseSplitRepository

class RepositoryService:
    """Centralized service to fetch joined data for CLI or API"""

    def __init__(self):
        self.user_repo = UserRepository()
        self.group_repo = GroupRepository()
        self.expense_repo = ExpenseRepository()
        self.split_repo = ExpenseSplitRepository()

    def get_user_expenses(self, user_id: int):
        """Return all expenses created by a user along with splits"""
        expenses = self.expense_repo.list_expenses()
        user_expenses = [exp for exp in expenses if exp.paid_by == user_id]
        for exp in user_expenses:
            exp['splits'] = self.split_repo.get_expense_with_splits(exp['expense_id'])['splits']
        return user_expenses

    def get_group_expenses(self, group_id: int):
        """Return all expenses in a group with user names and splits"""
        return self.split_repo.list_group_expenses(group_id)

    def get_group_members(self, group_id: int):
        """Fetch members of a group"""
        return self.group_repo.list_members(group_id)
