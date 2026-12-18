
from decimal import Decimal

from marketplace.repositories.cart import (
    get_cart_items,
    add_cart_item,
    update_cart_item,
    delete_cart_item
)


def get_cart_service(user_id):
    rows = get_cart_items(user_id)

    items = []
    total_amount = Decimal("0.00")

    for row in rows:
        subtotal = row[3] * row[4]
        total_amount += subtotal

        items.append({
            "id": row[0],
            "product_id": row[1],
            "product_name": row[2],
            "unit_price": row[3],
            "quantity": row[4],
            "subtotal": subtotal,
            "stock": row[5]
        })

    return {
        "items": items,
        "total_amount": total_amount
    }


def add_cart_item_service(user_id, data):
    return add_cart_item(
        user_id,
        data.product_id,
        data.quantity
    )


def update_cart_item_service(user_id, item_id, quantity):
    return update_cart_item(user_id, item_id, quantity)


def delete_cart_item_service(user_id, item_id):
    return delete_cart_item(user_id, item_id)
