
from marketplace.connections.database import get_connection


def get_or_create_cart(user_id):
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO carts (user_id)
            VALUES (%s)
            ON CONFLICT (user_id) DO NOTHING
            """,
            (user_id,)
        )

        cart = conn.execute(
            """
            SELECT id
            FROM carts
            WHERE user_id = %s
            """,
            (user_id,)
        ).fetchone()

    return cart[0]


def get_cart_items(user_id):
    with get_connection() as conn:
        cart = conn.execute(
            """
            SELECT id
            FROM carts
            WHERE user_id = %s
            """,
            (user_id,)
        ).fetchone()

        if cart is None:
            return []

        rows = conn.execute(
            """
            SELECT
                ci.id,
                p.id,
                p.name,
                p.price,
                ci.quantity,
                p.stock
            FROM cart_items ci
            JOIN products p ON p.id = ci.product_id
            WHERE ci.cart_id = %s
            ORDER BY ci.id
            """,
            (cart[0],)
        ).fetchall()

    return rows


def add_cart_item(user_id, product_id, quantity):
    with get_connection() as conn:
        product = conn.execute(
            """
            SELECT id, stock
            FROM products
            WHERE id = %s
            FOR UPDATE
            """,
            (product_id,)
        ).fetchone()

        if product is None:
            return "product_not_found"

        cart = conn.execute(
            """
            INSERT INTO carts (user_id)
            VALUES (%s)
            ON CONFLICT (user_id) DO UPDATE
            SET updated_at = CURRENT_TIMESTAMP
            RETURNING id
            """,
            (user_id,)
        ).fetchone()

        cart_id = cart[0]

        existing = conn.execute(
            """
            SELECT quantity
            FROM cart_items
            WHERE cart_id = %s AND product_id = %s
            FOR UPDATE
            """,
            (cart_id, product_id)
        ).fetchone()

        new_quantity = quantity

        if existing is not None:
            new_quantity += existing[0]

        if new_quantity > product[1]:
            return "insufficient_stock"

        conn.execute(
            """
            INSERT INTO cart_items (cart_id, product_id, quantity)
            VALUES (%s, %s, %s)
            ON CONFLICT (cart_id, product_id)
            DO UPDATE SET quantity = EXCLUDED.quantity
            """,
            (cart_id, product_id, new_quantity)
        )

        conn.execute(
            """
            UPDATE carts
            SET updated_at = CURRENT_TIMESTAMP
            WHERE id = %s
            """,
            (cart_id,)
        )

    return True


def update_cart_item(user_id, item_id, quantity):
    with get_connection() as conn:
        item = conn.execute(
            """
            SELECT ci.product_id, p.stock
            FROM cart_items ci
            JOIN carts c ON c.id = ci.cart_id
            JOIN products p ON p.id = ci.product_id
            WHERE ci.id = %s AND c.user_id = %s
            FOR UPDATE OF ci, p
            """,
            (item_id, user_id)
        ).fetchone()

        if item is None:
            return "item_not_found"

        if quantity > item[1]:
            return "insufficient_stock"

        conn.execute(
            """
            UPDATE cart_items
            SET quantity = %s
            WHERE id = %s
            """,
            (quantity, item_id)
        )

        conn.execute(
            """
            UPDATE carts
            SET updated_at = CURRENT_TIMESTAMP
            WHERE user_id = %s
            """,
            (user_id,)
        )

    return True


def delete_cart_item(user_id, item_id):
    with get_connection() as conn:
        result = conn.execute(
            """
            DELETE FROM cart_items ci
            USING carts c
            WHERE ci.cart_id = c.id
            AND c.user_id = %s
            AND ci.id = %s
            RETURNING ci.id
            """,
            (user_id, item_id)
        ).fetchone()

        if result is None:
            return False

        conn.execute(
            """
            UPDATE carts
            SET updated_at = CURRENT_TIMESTAMP
            WHERE user_id = %s
            """,
            (user_id,)
        )

    return True


def clear_cart(user_id):
    with get_connection() as conn:
        conn.execute(
            """
            DELETE FROM cart_items ci
            USING carts c
            WHERE ci.cart_id = c.id
            AND c.user_id = %s
            """,
            (user_id,)
        )

        conn.execute(
            """
            UPDATE carts
            SET updated_at = CURRENT_TIMESTAMP
            WHERE user_id = %s
            """,
            (user_id,)
        )
