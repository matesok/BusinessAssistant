import sqlite3
from contextlib import contextmanager


@contextmanager
def get_connection():
    conn = sqlite3.connect(
        database='chatbot.db',
        check_same_thread=False
    )
    try:
        yield conn
    finally:
        conn.close()
