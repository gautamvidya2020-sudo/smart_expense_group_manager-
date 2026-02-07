from domain.group import Group
from persistence.group_repo import GroupRepository

class GroupService:
    def __init__(self, group_repo: GroupRepository):
        # Dependency injection: service depends on repository
        self.group_repo = group_repo

    def create_group(self, group_id: int, name: str):
        group = Group(group_id, name)
        self.group_repo.create_group(group)
        return group

    def list_groups(self):
        return self.group_repo.list_groups()

    def update_group(self, group_id, name=None):
        self.group_repo.update_group(group_id, name)

    def delete_group(self, group_id):
        self.group_repo.delete_group(group_id)

    # Membership
    def add_member(self, group_id, user_id):
        self.group_repo.add_member(group_id, user_id)

    def remove_member(self, group_id, user_id):
        self.group_repo.remove_member(group_id, user_id)

    def list_members(self, group_id):
        return self.group_repo.list_members(group_id)