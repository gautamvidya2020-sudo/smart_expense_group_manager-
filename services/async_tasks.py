"""Background async workers for the application.

This module provides a NotificationWorker that runs in a background thread
with its own asyncio loop and processes notification events placed on a
queue. The worker logs notifications using the notification logger.
"""
import asyncio
import threading
import logging
from typing import Any, Dict

from config.logger import setup_notification_logger

_worker_thread = None
_queue: asyncio.Queue[Dict[str, Any]] | None = None


def _start_loop_in_thread(loop: asyncio.AbstractEventLoop):
    asyncio.set_event_loop(loop)
    loop.run_forever()


async def _notification_consumer(queue: asyncio.Queue):
    notif_logger = setup_notification_logger()
    logger = logging.getLogger("expense_app")
    while True:
        try:
            event = await queue.get()
            # Process event - write structured message to notifications log
            msg = f"NOTIFICATION: type={event.get('type')} payload={event.get('payload')}"
            notif_logger.info(msg)
            logger.info(f"Notification processed: {msg}")
        except Exception as exc:
            logger.exception("Error in notification consumer: %s", exc)


def start_notification_worker():
    """Start the notification worker in a background thread.

    Safe to call multiple times; it will only create one worker.
    """
    global _worker_thread, _queue
    if _worker_thread is not None and _worker_thread.is_alive():
        return

    loop = asyncio.new_event_loop()
    _queue = asyncio.Queue()
    coro = _notification_consumer(_queue)
    loop.create_task(coro)

    _worker_thread = threading.Thread(target=_start_loop_in_thread, args=(loop,), daemon=True)
    _worker_thread.start()


def enqueue_notification(event: Dict[str, Any]):
    """Place a notification event on the worker queue for async processing.

    If the worker is not started, start it automatically.
    """
    global _queue
    if _queue is None:
        start_notification_worker()

    # Use asyncio.run_coroutine_threadsafe to put item into the queue
    # If queue was created, try to put the event on it; otherwise fallback to logging
    if _queue is not None:
        try:
            _queue.put_nowait(event)
            return
        except Exception:
            pass

    # Fallback: log directly (synchronous)
    from config.logger import setup_logger

    logger = setup_logger()
    logger.info(f"Notification (fallback): {event}")
