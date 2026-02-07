import unittest
from domain.expenses import Expense
from domain.split_strategy import EqualSplitStrategy, CustomSplitStrategy, PercentageSplitStrategy

class TestSplitStrategies(unittest.TestCase):
    def test_equal_split(self):
        expense = Expense(1, 1, 100, 120, "Dinner")
        expense.members = [1,2,3]
        splits = EqualSplitStrategy().split(expense)
        self.assertEqual(splits, {1:40, 2:40, 3:40})

    def test_custom_split(self):
        expense = Expense(2, 1, 100, 120, "Lunch")
        expense.custom_shares = {1:50,2:30,3:40}
        splits = CustomSplitStrategy().split(expense)
        self.assertEqual(splits, {1:50,2:30,3:40})

    def test_percentage_split(self):
        expense = Expense(3, 1, 100, 200, "Snacks")
        expense.percentages = {1:50,2:50}
        splits = PercentageSplitStrategy().split(expense)
        self.assertEqual(splits, {1:100,2:100})

if __name__ == "__main__":
    unittest.main()
