import os

from dotenv import load_dotenv
from psycopg_pool import ConnectionPool

load_dotenv()

_pool = ConnectionPool(
    kwargs={
        "host": os.getenv("DB_HOST"),
        "port": os.getenv("DB_PORT"),
        "dbname": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
    },
    min_size=1,
    max_size=10,
    open=False,
)


def open_pool():
    _pool.open(wait=True)


def close_pool():
    _pool.close()


def get_connection():
    return _pool.connection()
