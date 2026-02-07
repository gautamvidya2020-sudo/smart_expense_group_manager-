import logging

def setup_logger():
    logger = logging.getLogger("expense_app")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        file_handler = logging.FileHandler("app.log")
        file_handler.setFormatter(formatter)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger


def setup_notification_logger():
    """Separate logger for notifications written to `notifications.log`.

    Using a dedicated logger/file makes it easy to surface notification
    events independently from general application logs.
    """
    notif_logger = logging.getLogger("expense_notifications")
    notif_logger.setLevel(logging.INFO)

    if not notif_logger.handlers:
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        file_handler = logging.FileHandler("notifications.log")
        file_handler.setFormatter(formatter)
        notif_logger.addHandler(file_handler)

    return notif_logger
