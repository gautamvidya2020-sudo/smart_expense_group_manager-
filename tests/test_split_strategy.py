import pytest
from domain.split_strategy import EqualSplitStrategy, CustomSplitStrategy, PercentageSplitStrategy
from domain.expenses import Expense

def test_equal_split():
    exp = Expense(1, paid_by=1, group_id=1, amount=100, description="Dinner")
    members = [1, 2, 3]
    strategy = EqualSplitStrategy()
    exp.members = members
    splits = strategy.split(exp)
    assert splits == {1: 33.33, 2: 33.33, 3: 33.33}

def test_custom_split():
    exp = Expense(2, paid_by=1, group_id=1, amount=100, description="Groceries")
    custom_shares = {1: 40, 2: 30, 3: 30}
    strategy = CustomSplitStrategy()
    exp.custom_shares = custom_shares
    splits = strategy.split(exp)
    assert splits == custom_shares

def test_percentage_split():
    exp = Expense(3, paid_by=1, group_id=1, amount=200, description="Trip")
    percentages = {1: 50, 2: 25, 3: 25}
    strategy = PercentageSplitStrategy()
    exp.percentages = percentages
    splits = strategy.split(exp)
    assert splits == {1: 100.0, 2: 50.0, 3: 50.0}
