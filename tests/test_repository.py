import unittest
from services.repository_service import RepositoryService

class TestRepositoryService(unittest.TestCase):
    def setUp(self):
        self.repo_service = RepositoryService()

    def test_group_expenses(self):
        group_id = 1
        expenses = self.repo_service.get_group_expenses(group_id)
        self.assertIsInstance(expenses, list)

    def test_user_expenses(self):
        user_id = 1
        expenses = self.repo_service.get_user_expenses(user_id)
        self.assertIsInstance(expenses, list)

    def test_group_members(self):
        group_id = 1
        members = self.repo_service.get_group_members(group_id)
        self.assertIsInstance(members, list)

if __name__ == "__main__":
    unittest.main()
