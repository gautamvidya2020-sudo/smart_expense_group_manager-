"""Authentication CLI functions for login and registration."""
from services.auth_service import AuthService


def login_cli(auth_service: AuthService) -> bool:
    """Handle user login."""
    print("\n=== LOGIN ===")
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    
    success, message = auth_service.login(username, password)
    print(message)
    return success


def register_cli(auth_service: AuthService) -> bool:
    """Handle user registration."""
    print("\n=== REGISTER NEW ACCOUNT ===")
    username = input("Username: ").strip()
    
    if not username:
        print("Username cannot be empty")
        return False
    
    email = input("Email: ").strip()
    name = input("Full Name: ").strip()
    password = input("Password (min 8 chars, must include letter and number): ").strip()
    confirm_password = input("Confirm Password: ").strip()
    
    if password != confirm_password:
        print("Passwords do not match!")
        return False
    
    success, message = auth_service.register(username, email, name, password)
    print(message)
    return success


def show_auth_menu():
    """Display the authentication menu."""
    print("\n" + "="*50)
    print("  SMART GROUP EXPENSE MANAGER")
    print("="*50)
    print("1. Login")
    print("2. Register")
    print("3. Exit")
    print("="*50)
