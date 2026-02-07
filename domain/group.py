class Group:
    def __init__(self, group_id: int, name: str):
        self.group_id = group_id
        self.name = name
        self.members = []  # List of User objects

    def add_member(self, user):
        self.members.append(user)

    def __repr__(self):
        return f"Group({self.group_id}, {self.name}, Members: {len(self.members)})"