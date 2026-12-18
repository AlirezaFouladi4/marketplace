

from marketplace.connections.database import get_connection


def create_product(vendor_id, name, description, price, stock):
    with get_connection() as conn:
        product = conn.execute(
            """
            INSERT INTO products (
                vendor_id, name, description, price, stock
            )
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id, vendor_id, name, description, price, stock
            """,
            (vendor_id, name, description, price, stock)
        ).fetchone()

    return product


def get_all_products(
    search=None,
    min_price=None,
    max_price=None,
    sort_by="newest",
    sort_order="desc",
    limit=20,
    offset=0
):
    query = """
        SELECT id, vendor_id, name, description, price, stock
        FROM products
        WHERE 1=1
    """

    values = []

    if search:
        query += " AND (name ILIKE %s OR description ILIKE %s)"
        values.extend([f"%{search}%", f"%{search}%"])

    if min_price is not None:
        query += " AND price >= %s"
        values.append(min_price)

    if max_price is not None:
        query += " AND price <= %s"
        values.append(max_price)

    sort_columns = {
        "price": "price",
        "newest": "id"
    }

    sort_column = sort_columns.get(sort_by, "id")
    sort_direction = "ASC" if sort_order == "asc" else "DESC"

    query += f" ORDER BY {sort_column} {sort_direction}"
    query += " LIMIT %s OFFSET %s"

    values.extend([limit, offset])

    with get_connection() as conn:
        products = conn.execute(query, values).fetchall()

    return products


def get_product_by_id(product_id):
    with get_connection() as conn:
        product = conn.execute(
            """
            SELECT id, vendor_id, name, description, price, stock
            FROM products
            WHERE id = %s
            """,
            (product_id,)
        ).fetchone()

    return product


def get_products_by_vendor_id(vendor_id):
    with get_connection() as conn:
        products = conn.execute(
            """
            SELECT id, vendor_id, name, description, price, stock
            FROM products
            WHERE vendor_id = %s
            ORDER BY id
            """,
            (vendor_id,)
        ).fetchall()

    return products


def update_product(product_id, updates):
    allowed_fields = {"name", "description", "price", "stock"}

    fields = []
    values = []

    for field, value in updates.items():
        if field in allowed_fields:
            fields.append(f"{field} = %s")
            values.append(value)

    if not fields:
        return get_product_by_id(product_id)

    values.append(product_id)

    query = f"""
        UPDATE products
        SET {", ".join(fields)}
        WHERE id = %s
        RETURNING id, vendor_id, name, description, price, stock
    """

    with get_connection() as conn:
        product = conn.execute(query, values).fetchone()

    return product


def delete_product(product_id):
    with get_connection() as conn:
        product = conn.execute(
            """
            DELETE FROM products
            WHERE id = %s
            RETURNING id
            """,
            (product_id,)
        ).fetchone()

    return product

