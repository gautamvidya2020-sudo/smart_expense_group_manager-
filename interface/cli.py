from services.user_service import UserService
from services.group_service import GroupService
from services.expense_service import ExpenseService
from services.balance_service import BalanceService
from persistence.user_repo import UserRepository
from persistence.group_repo import GroupRepository
from persistence.expense_repo import ExpenseRepository
from domain.expenses import Expense
from config.logger import setup_logger

logger = setup_logger()


def input_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input, must be an integer.")


def input_float(prompt):
    while True:
        try:
            val = float(input(prompt))
            if val < 0:
                print("Value must be positive.")
                continue
            return val
        except ValueError:
            print("Invalid input, must be a number.")


def add_expense_cli(expense_service):
    try:
        expense_id = input_int("Expense ID: ")
        group_id = input_int("Group ID: ")
        amount = input_float("Amount: ")
        description = input("Description: ").strip()
        
        # Ask for payment mode
        payment_mode = input("Single payer or multiple payers? (s/m): ").lower()
        
        # Create expense object
        if payment_mode == 'm':
            # Multiple payers
            payments_input = input("Enter payer_id:amount pairs comma-separated (e.g., 101:60,102:40): ")
            payments = {}
            for pair in payments_input.split(","):
                payer_id, paid_amount = pair.split(":")
                payments[int(payer_id)] = float(paid_amount)
            
            # Create expense with first payer as paid_by (for backward compatibility)
            first_payer = list(payments.keys())[0]
            expense = Expense(expense_id, first_payer, group_id, amount, description)
            expense.payments = payments
        else:
            # Single payer (default)
            paid_by = input_int("Paid by user ID: ")
            expense = Expense(expense_id, paid_by, group_id, amount, description)
        
        strategy = input("Split strategy (equal/custom/percentage): ").lower()

        if strategy == "equal":
            members = list(map(int, input("Enter member IDs separated by comma: ").split(",")))
            splits = expense_service.add_expense(expense, "equal", members=members)
        elif strategy == "custom":
            shares_input = input("Enter user_id:amount pairs comma-separated (e.g., 1:50,2:30): ")
            custom_shares = {int(u.split(":")[0]): float(u.split(":")[1]) for u in shares_input.split(",")}
            splits = expense_service.add_expense(expense, "custom", custom_shares=custom_shares)
        elif strategy == "percentage":
            percentages_input = input("Enter user_id:percentage pairs comma-separated (e.g., 1:60,2:40): ")
            percentages = {int(u.split(":")[0]): float(u.split(":")[1]) for u in percentages_input.split(",")}
            splits = expense_service.add_expense(expense, "percentage", percentages=percentages)
        else:
            print("Invalid strategy")
            return

        print("Expense added with splits:", splits)
        logger.info(f"Added expense {expense_id} using {strategy} strategy")

    except Exception as e:
        print("Failed to add expense:", e)
        logger.error(f"Error adding expense: {e}")



def main(services=None):
    """Run the interactive CLI.

    If `services` is provided it should be a dict created by
    `main.create_services()` containing pre-wired service and repo
    instances. This makes the CLI easier to test and allows a single
    wiring location in `main.py`.
    """
    # Initialize services if not injected
    if services is None:
        user_service = UserService(UserRepository())
        group_service = GroupService(GroupRepository())
        expense_service = ExpenseService()
        balance_service = BalanceService(ExpenseRepository(), GroupRepository())
    else:
        user_service = services.get("user_service")
        group_service = services.get("group_service")
        expense_service = services.get("expense_service")
        balance_service = services.get("balance_service")

    while True:
        print("\n--- Smart Group Expense Manager ---")
        print("1. Add User\n2. List Users\n3. Update User\n4. Delete User")
        print("5. Add Group\n6. List Groups\n7. Update Group\n8. Delete Group")
        print("9. Add Member\n10. Remove Member\n11. List Members")
        print("12. Add Expense\n13. View Balances\n14. View Settlements\n0. Exit")
        choice = input("Select option: ").strip()

        try:
            if choice == '1':
                username = input("Username: ").strip()
                name = input("Name: ").strip()
                email = input("Email: ").strip()
                password = input("Password (min 8 chars, must include letter and number): ").strip()
                
                # Check password validity (could use AuthService but keeping it inline for simplicity here or delegate)
                auth_service = services.get("auth_service")
                success, message = auth_service.register(username, email, name, password)
                print(message)
                if success:
                    logger.info(f"User added: {username}")

            elif choice == '2':
                users = user_service.list_users()
                print(users)

            elif choice == '3':
                user_id = input_int("User ID to update: ")
                name = input("New Name (leave blank to skip): ").strip() or None
                email = input("New Email (leave blank to skip): ").strip() or None
                user_service.update_user(user_id, name, email)
                logger.info(f"User updated: {user_id}")

            elif choice == '4':
                user_id = input_int("User ID to delete: ")
                user_service.delete_user(user_id)
                logger.info(f"User deleted: {user_id}")

            elif choice == '5':
                group_id = input_int("Group ID: ")
                name = input("Group Name: ").strip()
                group_service.create_group(group_id, name)
                logger.info(f"Group added: {group_id}")

            elif choice == '6':
                groups = group_service.list_groups()
                print(groups)

            elif choice == '7':
                group_id = input_int("Group ID to update: ")
                name = input("New Name: ").strip()
                group_service.update_group(group_id, name)
                logger.info(f"Group updated: {group_id}")

            elif choice == '8':
                group_id = input_int("Group ID to delete: ")
                group_service.delete_group(group_id)
                logger.info(f"Group deleted: {group_id}")

            elif choice == '9':
                group_id = input_int("Group ID: ")
                user_id = input_int("User ID: ")
                group_service.add_member(group_id, user_id)
                logger.info(f"Added member {user_id} to group {group_id}")

            elif choice == '10':
                group_id = input_int("Group ID: ")
                user_id = input_int("User ID: ")
                group_service.remove_member(group_id, user_id)
                logger.info(f"Removed member {user_id} from group {group_id}")

            elif choice == '11':
                group_id = input_int("Group ID: ")
                members = group_service.list_members(group_id)
                print(members)

            elif choice == '12':
                add_expense_cli(expense_service)

            elif choice == '13':
                group_id = input_int("Group ID: ")
                balances = balance_service.compute_balances(group_id)
                print("Balances:")
                for user_id, amount in balances.items():
                    print(f"User {user_id}: {amount}")

            elif choice == '14':
                group_id = input_int("Group ID: ")
                settlements = balance_service.suggest_settlements(group_id)
                print("Settlements:")
                for debtor, creditor, amt in settlements:
                    print(f"User {debtor} pays User {creditor}: {amt}")

            elif choice == '0':
                print("Exiting...")
                break

            else:
                print("Invalid choice, try again.")

        except Exception as e:
            print("Error:", e)
            logger.error(f"Error handling option {choice}: {e}")


if __name__ == "__main__":
    main()
