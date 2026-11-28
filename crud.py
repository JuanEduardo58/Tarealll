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


def update_item(item_id, name, price):
    with get_connection() as conn:
        cur = conn.execute(
            "UPDATE items SET name = ?, price = ? WHERE id = ?",
            (name, price, item_id),
        )
        return cur.rowcount > 0


def delete_item(item_id):
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM items WHERE id = ?", (item_id,))
        return cur.rowcount > 0