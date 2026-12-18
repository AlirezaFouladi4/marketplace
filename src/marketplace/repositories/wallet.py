
from marketplace.connections.database import get_connection


def get_or_create_wallet(user_id):
    with get_connection() as conn:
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
            SELECT balance
            FROM wallets
            WHERE user_id = %s
            """,
            (user_id,)
        ).fetchone()

    return wallet[0]


def deposit_wallet(user_id, amount):
    with get_connection() as conn:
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
            UPDATE wallets
            SET balance = balance + %s,
                updated_at = CURRENT_TIMESTAMP
            WHERE user_id = %s
            RETURNING id, balance
            """,
            (amount, user_id)
        ).fetchone()

        conn.execute(
            """
            INSERT INTO wallet_transactions (
                wallet_id,
                transaction_type,
                amount,
                balance_after,
                description
            )
            VALUES (%s, 'deposit', %s, %s, %s)
            """,
            (
                wallet[0],
                amount,
                wallet[1],
                "Test wallet deposit"
            )
        )

    return wallet[1]


def get_wallet_transactions(user_id):
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT
                wt.id,
                wt.order_id,
                wt.transaction_type,
                wt.amount,
                wt.balance_after,
                wt.description,
                wt.created_at
            FROM wallet_transactions wt
            JOIN wallets w ON w.id = wt.wallet_id
            WHERE w.user_id = %s
            ORDER BY wt.created_at DESC, wt.id DESC
            """,
            (user_id,)
        ).fetchall()

    return rows
