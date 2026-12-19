


from marketplace.connections.database import get_connection


def create_product(vendor_id, name, description, price, stock):
    with get_connection() as conn:
        product = conn.execute(
            """
            INSERT INTO products (
                vendor_id, name, description, price, stock
            )
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id, vendor_id, name, description, price, stock, rating
            """,
            (vendor_id, name, description, price, stock)
        ).fetchone()

    return product



def get_all_products(
    search=None,
    min_price=None,
    max_price=None,
    min_rating=None,
    max_rating=None,
    city=None,
    sort_by="newest",
    sort_order="desc",
    limit=20,
    offset=0
):
    query = """
        SELECT
            p.id,
            p.vendor_id,
            p.name,
            p.description,
            p.price,
            p.stock,
            p.rating
        FROM products p
        JOIN vendors v ON v.id = p.vendor_id

        LEFT JOIN (
            SELECT
                oi.product_id,
                SUM(oi.quantity) AS total_sold
            FROM order_items oi
            JOIN orders o ON o.id = oi.order_id
            WHERE
                o.payment_status = 'paid'
                AND o.status != 'cancelled'
                AND oi.product_id IS NOT NULL
            GROUP BY oi.product_id
        ) sales ON sales.product_id = p.id

        WHERE 1=1
    """

    values = []

    if search:
        query += " AND (p.name ILIKE %s OR p.description ILIKE %s)"
        values.extend([f"%{search}%", f"%{search}%"])

    if min_price is not None:
        query += " AND p.price >= %s"
        values.append(min_price)

    if max_price is not None:
        query += " AND p.price <= %s"
        values.append(max_price)

    if min_rating is not None:
        query += " AND p.rating >= %s"
        values.append(min_rating)

    if max_rating is not None:
        query += " AND p.rating <= %s"
        values.append(max_rating)

    if city:
        query += " AND v.city ILIKE %s"
        values.append(f"%{city}%")

    sort_columns = {
        "price": "p.price",
        "newest": "p.id",
        "sales": "COALESCE(sales.total_sold, 0)"
    }

    sort_column = sort_columns.get(sort_by, "p.id")
    sort_direction = "ASC" if sort_order == "asc" else "DESC"

    query += f" ORDER BY {sort_column} {sort_direction}, p.id DESC"
    query += " LIMIT %s OFFSET %s"

    values.extend([limit, offset])

    with get_connection() as conn:
        products = conn.execute(query, values).fetchall()

    return products



def get_product_by_id(product_id):
    with get_connection() as conn:
        product = conn.execute(
            """
            SELECT id, vendor_id, name, description, price, stock, rating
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
            SELECT id, vendor_id, name, description, price, stock, rating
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
        RETURNING id, vendor_id, name, description, price, stock, rating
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


