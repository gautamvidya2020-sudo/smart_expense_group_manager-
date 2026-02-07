import unittest
from services.user_service import UserService
from persistence.user_repo import UserRepository

class TestUserService(unittest.TestCase):
    def setUp(self):
        self.user_service = UserService(UserRepository())

    def test_add_list_delete_user(self):
        user = self.user_service.register_user(1, "Alice", "alice@test.com")
        users = self.user_service.list_users()
        self.assertTrue(any(u['user_id'] == 1 for u in users))
        self.user_service.delete_user(1)
        users = self.user_service.list_users()
        self.assertFalse(any(u['user_id'] == 1 for u in users))

if __name__ == "__main__":
    unittest.main()
