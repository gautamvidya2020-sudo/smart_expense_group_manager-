from abc import ABC, abstractmethod

class SplitStrategy(ABC):
    @abstractmethod
    def split(self, expense) -> dict:
        """Calculate and return a mapping of user_id -> share amount."""
        ...

# -------- Equal Split --------
class EqualSplitStrategy(SplitStrategy):
    def split(self, expense):
        n = len(expense.members)
        share = expense.amount / n
        return {user_id: share for user_id in expense.members}

# -------- Custom Split --------
class CustomSplitStrategy(SplitStrategy):
    def split(self, expense):
        # expense.custom_shares should be a dict {user_id: amount}
        return expense.custom_shares

# -------- Percentage Split --------
class PercentageSplitStrategy(SplitStrategy):
    def split(self, expense):
        # expense.percentages should be a dict {user_id: percentage}
        return {user_id: expense.amount * pct / 100 for user_id, pct in expense.percentages.items()}

# -------- Factory --------
class SplitStrategyFactory:
    @staticmethod
    def get_strategy(key):
        if key == "equal":
            return EqualSplitStrategy()
        elif key == "custom":
            return CustomSplitStrategy()
        elif key == "percentage":
            return PercentageSplitStrategy()
        else:
            raise ValueError(f"Unknown split strategy: {key}")
