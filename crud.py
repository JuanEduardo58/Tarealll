from db import get_connection


def create_item(name, price):
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO items (name, price) VALUES (?, ?)", (name, price)
        )
        return cur.lastrowid


def list_items():
    with get_connection() as conn:
        return conn.execute(
            "SELECT id, name, price FROM items ORDER BY id"
        ).fetchall()