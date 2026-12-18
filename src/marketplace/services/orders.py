

from marketplace.repositories.orders import (
    create_order,
    get_orders_by_user,
    get_order_by_id
)


def order_rows_to_list(rows):
    orders = {}

    for row in rows:
        order_id = row[0]

        if order_id not in orders:
            orders[order_id] = {
                "id": row[0],
                "user_id": row[1],
                "total_amount": row[2],
                "status": row[3],
                "created_at": row[4],
                "payment_method": row[5],
                "payment_status": row[6],
                "wallet_amount": row[7],
                "gateway_amount": row[8],
                "items": []
            }

        if row[9] is not None:
            orders[order_id]["items"].append({
                "id": row[9],
                "product_id": row[10],
                "product_name": row[11],
                "quantity": row[12],
                "unit_price": row[13]
            })

    return list(orders.values())


def create_order_service(user_id):
    result = create_order(user_id)

    if isinstance(result, str):
        return result

    rows = get_order_by_id(result, user_id)

    return order_rows_to_list(rows)[0]


def get_orders_service(user_id, search=None):
    rows = get_orders_by_user(user_id, search)

    return order_rows_to_list(rows)


def get_order_service(order_id, user_id):
    rows = get_order_by_id(order_id, user_id)

    if not rows:
        return None

    return order_rows_to_list(rows)[0]

