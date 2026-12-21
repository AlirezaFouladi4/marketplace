
from decimal import Decimal

from marketplace.connections.database import get_connection


def create_order(user_id):
    with get_connection() as conn:
        cart = conn.execute(
            """
            SELECT id
            FROM carts
            WHERE user_id = %s
            FOR UPDATE
            """,
            (user_id,)
        ).fetchone()

        if cart is None:
            return "empty_cart"

        cart_id = cart[0]

        items = conn.execute(
            """
            SELECT
                ci.product_id,
                ci.quantity,
                p.name,
                p.price,
                p.stock
            FROM cart_items ci
            JOIN products p ON p.id = ci.product_id
            WHERE ci.cart_id = %s
            ORDER BY p.id
            FOR UPDATE OF ci, p
            """,
            (cart_id,)
        ).fetchall()

        if not items:
            return "empty_cart"

        total_amount = Decimal("0.00")

        for item in items:
            if item[4] < item[1]:
                return "insufficient_stock"

            total_amount += item[3] * item[1]

        conn.execute(
            """
            INSERT INTO wallets (user_id)
            VALUES (%s)
            ON CONFLICT (user_id) DO NOTHING
            """,
            (user_id,)
        )

        wallet = conn.execute(
            """
            SELECT id, balance
            FROM wallets
            WHERE user_id = %s
            FOR UPDATE
            """,
            (user_id,)
        ).fetchone()

        if wallet[1] < total_amount:
            return "insufficient_balance"

        updated_wallet = conn.execute(
            """
            UPDATE wallets
            SET balance = balance - %s,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = %s AND balance >= %s
            RETURNING balance
            """,
            (total_amount, wallet[0], total_amount)
        ).fetchone()

        if updated_wallet is None:
            return "insufficient_balance"

        order = conn.execute(
            """
            INSERT INTO orders (
                user_id,
                total_amount,
                payment_method,
                payment_status,
                wallet_amount,
                gateway_amount
            )
            VALUES (%s, %s, 'wallet', 'paid', %s, 0)
            RETURNING id
            """,
            (user_id, total_amount, total_amount)
        ).fetchone()

        order_id = order[0]

        for item in items:
            product_id = item[0]
            quantity = item[1]
            product_name = item[2]
            price = item[3]

            conn.execute(
                """
                INSERT INTO order_items (
                    order_id,
                    product_id,
                    product_name,
                    quantity,
                    unit_price
                )
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    order_id,
                    product_id,
                    product_name,
                    quantity,
                    price
                )
            )

            conn.execute(
                """
                UPDATE products
                SET stock = stock - %s,
                    sales_count = sales_count + %s
                WHERE id = %s
                """,
            (quantity, quantity, product_id)
        )

        conn.execute(
            """
            INSERT INTO wallet_transactions (
                wallet_id,
                order_id,
                transaction_type,
                amount,
                balance_after,
                description
            )
            VALUES (%s, %s, 'payment', %s, %s, %s)
            """,
            (
                wallet[0],
                order_id,
                total_amount,
                updated_wallet[0],
                f"Payment for order {order_id}"
            )
        )

        conn.execute(
            """
            DELETE FROM cart_items
            WHERE cart_id = %s
            """,
            (cart_id,)
        )

        conn.execute(
            """
            UPDATE carts
            SET updated_at = CURRENT_TIMESTAMP
            WHERE id = %s
            """,
            (cart_id,)
        )

    return order_id


def get_orders_by_user(user_id, search=None):
    query = """
        SELECT
            o.id,
            o.user_id,
            o.total_amount,
            o.status,
            o.created_at,
            o.payment_method,
            o.payment_status,
            o.wallet_amount,
            o.gateway_amount,
            oi.id,
            oi.product_id,
            oi.product_name,
            oi.quantity,
            oi.unit_price
        FROM orders o
        LEFT JOIN order_items oi ON oi.order_id = o.id
        WHERE o.user_id = %s
    """

    values = [user_id]

    if search:
        query += """
            AND EXISTS (
                SELECT 1
                FROM order_items searched_item
                WHERE searched_item.order_id = o.id
                AND searched_item.product_name ILIKE %s
            )
        """
        values.append(f"%{search}%")

    query += " ORDER BY o.created_at DESC, o.id DESC, oi.id"

    with get_connection() as conn:
        rows = conn.execute(query, values).fetchall()

    return rows


def get_order_by_id(order_id, user_id):
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT
                o.id,
                o.user_id,
                o.total_amount,
                o.status,
                o.created_at,
                o.payment_method,
                o.payment_status,
                o.wallet_amount,
                o.gateway_amount,
                oi.id,
                oi.product_id,
                oi.product_name,
                oi.quantity,
                oi.unit_price
            FROM orders o
            LEFT JOIN order_items oi ON oi.order_id = o.id
            WHERE o.id = %s AND o.user_id = %s
            ORDER BY oi.id
            """,
            (order_id, user_id)
        ).fetchall()

    return rows

