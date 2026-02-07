import mysql.connector
import os
from config.logger import setup_logger

logger = setup_logger()


def get_connection():
    """Return a MySQL connection.

    Priority for connection parameters:
    1. DB_* environment variables
    2. MYSQL_* environment variables (docker-compose convention)
    3. Defaults that make local host apps connect to the docker-compose MySQL
       (127.0.0.1:3307) so entries appear in the container's DB.
    """
    host = os.getenv("DB_HOST") or os.getenv("MYSQL_HOST") or "127.0.0.1"
    port = int(os.getenv("DB_PORT") or os.getenv("MYSQL_PORT") or 3307)
    user = os.getenv("DB_USER") or os.getenv("MYSQL_USER") or "root"
    password = os.getenv("DB_PASSWORD") or os.getenv("MYSQL_PASSWORD") or "rootpassword"
    database = os.getenv("DB_NAME") or os.getenv("MYSQL_DB") or "expense_db"

    logger.info(f"Connecting to DB host={host} port={port} user={user} db={database}")

    try:
        return mysql.connector.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database,
        )
    except mysql.connector.Error as e:
        logger.error(f"Database connection failed: {e}")
        raise