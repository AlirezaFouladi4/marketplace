

from marketplace.connections.database import get_connection


def create_vendor(name, description, address, owner_id, city):
    with get_connection() as conn:
        vendor = conn.execute(
            """
            INSERT INTO vendors (
                name, description, address, owner_id, city
            )
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id, name, description, address, owner_id, city
            """,
            (name, description, address, owner_id, city)
        ).fetchone()

    return vendor


def get_all_vendors(city=None, limit=20, offset=0):
    query = """
        SELECT id, name, description, address, owner_id, city
        FROM vendors
        WHERE 1=1
    """

    values = []

    if city:
        query += " AND city ILIKE %s"
        values.append(f"%{city}%")

    query += " ORDER BY id LIMIT %s OFFSET %s"
    values.extend([limit, offset])

    with get_connection() as conn:
        vendors = conn.execute(query, values).fetchall()

    return vendors


def get_vendor_by_id(vendor_id):
    with get_connection() as conn:
        vendor = conn.execute(
            """
            SELECT id, name, description, address, owner_id, city
            FROM vendors
            WHERE id = %s
            """,
            (vendor_id,)
        ).fetchone()

    return vendor


def update_vendor(vendor_id, owner_id, name, description, address, city):
    with get_connection() as conn:
        vendor = conn.execute(
            """
            UPDATE vendors
            SET
                name = COALESCE(%s, name),
                description = COALESCE(%s, description),
                address = COALESCE(%s, address),
                city = COALESCE(%s, city)
            WHERE id = %s AND owner_id = %s
            RETURNING id, name, description, address, owner_id, city
            """,
            (name, description, address, city, vendor_id, owner_id)
        ).fetchone()

    return vendor


def delete_vendor(vendor_id, owner_id):
    with get_connection() as conn:
        vendor = conn.execute(
            """
            DELETE FROM vendors
            WHERE id = %s AND owner_id = %s
            RETURNING id
            """,
            (vendor_id, owner_id)
        ).fetchone()

    return vendor

