
from marketplace.repositories.wallet import (
    get_or_create_wallet,
    deposit_wallet,
    get_wallet_transactions
)


def get_wallet_service(user_id):
    return {
        "balance": get_or_create_wallet(user_id)
    }


def deposit_wallet_service(user_id, amount):
    return deposit_wallet(user_id, amount)


def get_wallet_transactions_service(user_id):
    rows = get_wallet_transactions(user_id)

    return [
        {
            "id": row[0],
            "order_id": row[1],
            "transaction_type": row[2],
            "amount": row[3],
            "balance_after": row[4],
            "description": row[5],
            "created_at": row[6]
        }
        for row in rows
    ]
