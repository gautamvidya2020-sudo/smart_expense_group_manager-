from persistence.expense_repo import ExpenseRepository
from persistence.group_repo import GroupRepository
from collections import defaultdict
import heapq

class BalanceService:
    """
    Computes net balances per member and generates settlement suggestions
    """

    def __init__(self, expense_repo: ExpenseRepository, group_repo: GroupRepository):
        self.expense_repo = expense_repo
        self.group_repo = group_repo

    def compute_balances(self, group_id: int):
        """
        Returns a dict {user_id: net_balance}
        Positive -> others owe this user
        Negative -> user owes others
        """
        # Fetch all expenses in the group
        expenses = self.expense_repo.list_expenses_by_group(group_id)
        balances = defaultdict(float)

        for exp in expenses:
            # Handle multiple payers or single payer
            if exp.payments:
                # Multiple payers: each payer gets credit for what they paid minus their share
                for payer_id, amount_paid in exp.payments.items():
                    payer_share = float(exp.splits.get(payer_id, 0))
                    balances[payer_id] += float(amount_paid) - payer_share
                
                # Non-payers owe their share
                for user_id, share in exp.splits.items():
                    if user_id not in exp.payments:
                        balances[user_id] -= float(share)
            else:
                # Single payer (backward compatibility)
                for user_id, share in exp.splits.items():
                    if user_id == exp.paid_by:
                        balances[user_id] += float(exp.amount) - float(share)
                    else:
                        balances[user_id] -= float(share)

        return dict(balances)

    def suggest_settlements(self, group_id: int):
        """
        Returns a list of settlements: [(payer_id, receiver_id, amount), ...]
        Efficient algorithm using min-heap/max-heap
        """
        balances = self.compute_balances(group_id)

        # Split into creditors and debtors
        creditors = []
        debtors = []

        for user_id, amount in balances.items():
            if amount > 0:
                heapq.heappush(creditors, (-amount, user_id))  # max-heap
            elif amount < 0:
                heapq.heappush(debtors, (amount, user_id))     # min-heap

        settlements = []

        while creditors and debtors:
            credit_amt, credit_id = heapq.heappop(creditors)
            debt_amt, debt_id = heapq.heappop(debtors)

            settle_amt = min(-credit_amt, -debt_amt)
            settlements.append((debt_id, credit_id, settle_amt))

            # Update remaining balances
            credit_remaining = -credit_amt - settle_amt
            debt_remaining = debt_amt + settle_amt

            if credit_remaining > 0:
                heapq.heappush(creditors, (-credit_remaining, credit_id))
            if debt_remaining < 0:
                heapq.heappush(debtors, (debt_remaining, debt_id))

        return settlements
