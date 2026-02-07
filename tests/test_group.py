import unittest
from services.group_service import GroupService
from persistence.group_repo import GroupRepository
from persistence.user_repo import UserRepository
from domain.group import Group
from domain.user import User
from services.user_service import UserService

class TestGroupService(unittest.TestCase):
    def setUp(self):
        # Initialize repositories and service
        self.group_service = GroupService(GroupRepository())
        self.user_service = UserService(UserRepository())

        # Create test users
        self.user_service.register_user(1, "Alice", "alice@test.com")
        self.user_service.register_user(2, "Bob", "bob@test.com")

        # Create test group
        self.test_group_id = 100
        self.group_service.create_group(self.test_group_id, "Test Group")

    def tearDown(self):
        # Cleanup: delete users and group
        self.group_service.delete_group(self.test_group_id)
        self.user_service.delete_user(1)
        self.user_service.delete_user(2)

    # ---------------- CRUD TESTS ----------------
    def test_create_list_update_delete_group(self):
        # List groups and check creation
        groups = self.group_service.list_groups()
        self.assertTrue(any(g['group_id'] == self.test_group_id for g in groups))

        # Update group name
        self.group_service.update_group(self.test_group_id, "Updated Group")
        groups = self.group_service.list_groups()
        self.assertTrue(any(g['name'] == "Updated Group" for g in groups))

        # Delete group
        self.group_service.delete_group(self.test_group_id)
        groups = self.group_service.list_groups()
        self.assertFalse(any(g['group_id'] == self.test_group_id for g in groups))

        # Recreate group for membership tests
        self.group_service.create_group(self.test_group_id, "Test Group")

    # --------------- MEMBERSHIP TESTS ----------------
    def test_add_remove_list_members(self):
        # Add members
        self.group_service.add_member(self.test_group_id, 1)
        self.group_service.add_member(self.test_group_id, 2)

        # List members
        members = self.group_service.list_members(self.test_group_id)
        self.assertEqual(len(members), 2)
        self.assertTrue(any(m['user_id'] == 1 for m in members))
        self.assertTrue(any(m['user_id'] == 2 for m in members))

        # Remove a member
        self.group_service.remove_member(self.test_group_id, 2)
        members = self.group_service.list_members(self.test_group_id)
        self.assertEqual(len(members), 1)
        self.assertTrue(members[0]['user_id'] == 1)

if __name__ == "__main__":
    unittest.main()
