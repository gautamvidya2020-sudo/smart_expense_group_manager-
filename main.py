import argparse
import logging
import signal
import sys
import os
from pathlib import Path

from config.logger import setup_logger

logger = setup_logger()


def create_services():
    
    # Local imports to avoid import-time side effects if main isn't used
    from persistence.user_repo import UserRepository
    from persistence.group_repo import GroupRepository
    from persistence.expense_repo import ExpenseRepository
    from services.user_service import UserService
    from services.group_service import GroupService
    from services.expense_service import ExpenseService
    from services.balance_service import BalanceService
    from services.event_subject import EventSubject
    from services.notification_service import NotificationService
    from services.observers.logging_observer import LoggingObserver
    from services.observers.async_task_observer import AsyncTaskObserver
    from services.async_tasks import start_notification_worker
    from services.auth_service import AuthService

    # Create repositories
    user_repo = UserRepository()
    group_repo = GroupRepository()
    expense_repo = ExpenseRepository()

    # Set up Observer pattern for notifications
    event_subject = EventSubject()
    
    # Register observers
    logging_observer = LoggingObserver()
    async_task_observer = AsyncTaskObserver()
    
    event_subject.attach(logging_observer)
    event_subject.attach(async_task_observer)
    
    # Start async worker for background tasks
    start_notification_worker()
    
    # Create notification service with the configured event subject
    notification_service = NotificationService(event_subject)

    # Create business services
    user_service = UserService(user_repo)
    group_service = GroupService(group_repo)
    expense_service = ExpenseService(expense_repo, notification_service)
    balance_service = BalanceService(expense_repo, group_repo)
    
    # Create authentication service
    auth_service = AuthService(user_repo)

    return {
        "user_service": user_service,
        "group_service": group_service,
        "expense_service": expense_service,
        "balance_service": balance_service,
        "auth_service": auth_service,
        "user_repo": user_repo,
        "group_repo": group_repo,
        "expense_repo": expense_repo,
    }


def _handle_shutdown(signum, frame):
    logger.info("Received shutdown signal (%s). Exiting.", signum)
    sys.exit(0)


def run_interactive():
    """Run the interactive CLI with authentication.

    We keep the heavy-lifting CLI implementation in `interface.cli` and
    call it from here so `main.py` remains a small, testable entrypoint.
    """
    from interface.authenticated_main import authenticated_main
    services = create_services()
    authenticated_main(services)


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        prog="smart_group_expense_manager",
        description="Smart Group Expense Manager - run interactive CLI or other commands",
    )
    sub = parser.add_subparsers(dest="cmd", required=False)

    sub.add_parser("cli", help="Run interactive CLI (default)")
    sub.add_parser("version", help="Show package version")

    return parser.parse_args(argv)


def main(argv=None):
    # Ensure working directory is the project root (where main.py lives)
    try:
        project_root = Path(__file__).resolve().parent
        os.chdir(project_root)
    except Exception:
        # If chdir fails, continue; imports should still work if PYTHONPATH is set
        pass

    # Wire OS signals for graceful shutdown
    signal.signal(signal.SIGINT, _handle_shutdown)
    try:
        signal.signal(signal.SIGTERM, _handle_shutdown)
    except Exception:
        # Windows may raise if SIGTERM isn't supported; ignore safely
        pass

    args = parse_args(argv)

    logger.info("Starting Smart Group Expense Manager")

    try:
        if args.cmd is None or args.cmd == "cli":
            run_interactive()
        elif args.cmd == "version":
            # Keep version simple; future: read from package metadata
            print("Smart Group Expense Manager - version: 0.1.0")
        else:
            print("Unknown command. Use --help for usage.")

    except Exception as exc:
        logger.exception("Unhandled exception in main: %s", exc)
        raise
    finally:
        logger.info("Shutting down Smart Group Expense Manager")


if __name__ == "__main__":
    main()
