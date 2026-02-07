from domain.user import User
from persistence.user_repo import UserRepository

class UserService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    def register_user(self, user_id: int, name: str, email: str):
        user = User(user_id, name, email)
        self.user_repo.create_user(user)
        return user
    
    def list_users(self):
        return self.user_repo.list_users()

    def update_user(self, user_id, name=None, email=None):
        self.user_repo.update_user(user_id, name, email)

    def delete_user(self, user_id):
        self.user_repo.delete_user(user_id)