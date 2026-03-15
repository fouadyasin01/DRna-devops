import logging
import pymysql
from pymysql.cursors import DictCursor

logger = logging.getLogger(__name__)


def get_db_connection():
    import os
    config = {
        'host': os.environ.get('DB_HOST', 'localhost'),
        'port': int(os.environ.get('DB_PORT', 3306)),
        'user': os.environ.get('DB_USER', 'medicare'),
        'password': os.environ.get('DB_PASS', 'medicare123'),
        'database': os.environ.get('DB_NAME', 'medicare_db')
    }

    try:
        logger.info(f"Connecting to database at {config['host']}:{config['port']}")
        conn = pymysql.connect(
            host=config['host'],
            port=config['port'],
            user=config['user'],
            password=config['password'],
            database=config['database'],
            cursorclass=DictCursor,
            connect_timeout=5
        )
        logger.info("Database connection successful")
        return conn
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        return None


def execute_query(query, params=None, fetch_one=False):
    conn = get_db_connection()
    if conn is None:
        return [] if not fetch_one else None

    try:
        cursor = conn.cursor()
        cursor.execute(query, params)

        if fetch_one:
            result = cursor.fetchone()
        else:
            result = cursor.fetchall()

        conn.close()
        return result
    except Exception as e:
        logger.error(f"Query execution failed: {e}")
        return [] if not fetch_one else None


def execute_write(query, params=None):
    conn = get_db_connection()
    if conn is None:
        return None

    try:
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        result = cursor.lastrowid
        conn.close()
        return result
    except Exception as e:
        logger.error(f"Write query failed: {e}")
        conn.rollback()
        conn.close()
        return None
