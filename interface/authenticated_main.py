"""Main CLI entry point with authentication."""
from interface.auth_cli import login_cli, register_cli, show_auth_menu
from interface.cli import main as original_main
from services.session_manager import session
import logging

logger = logging.getLogger("expense_app")


def authenticated_main(services):
    """Main CLI loop with authentication."""
    auth_service = services["auth_service"]
    
    # Authentication loop
    while not session.is_authenticated():
        show_auth_menu()
        choice = input("Choose an option: ").strip()
        
        if choice == "1":
            if login_cli(auth_service):
                break
        elif choice == "2":
            if register_cli(auth_service):
                break
        elif choice == "3":
            print("Goodbye!")
            return
        else:
            print("Invalid choice")
    
    # Show logged-in user
    current_user = session.get_current_user()
    if current_user:
        print(f"\n✓ Logged in as: {current_user['name']} (@{current_user['username']})")
    
    # Run main application
    try:
        original_main(services)
    finally:
        # Logout on exit
        auth_service.logout()
        print("\nLogged out successfully!")
