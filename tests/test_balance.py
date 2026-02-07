import unittest
from services.balance_service import BalanceService
from persistence.expense_repo import ExpenseRepository
from persistence.group_repo import GroupRepository

class TestBalanceService(unittest.TestCase):
    def setUp(self):
        self.balance_service = BalanceService(ExpenseRepository(), GroupRepository())

    def test_compute_balances(self):
        balances = self.balance_service.compute_balances(group_id=1)
        self.assertIsInstance(balances, dict)

    def test_suggest_settlements(self):
        settlements = self.balance_service.suggest_settlements(group_id=1)
        self.assertIsInstance(settlements, list)

if __name__ == "__main__":
    unittest.main()
