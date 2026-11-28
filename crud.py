from db import get_connection


def create_item(name, price):
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO items (name, price) VALUES (?, ?)", (name, price)
        )
        return cur.lastrowid