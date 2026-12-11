
from marketplace.connections.database import get_connection


def create_vendor(name, description, address, owner_id):
    with get_connection() as conn:
        vendor = conn.execute(
            """
            INSERT INTO vendors (name, description, address, owner_id)
            VALUES (%s, %s, %s, %s)
            RETURNING id, name, description, address, owner_id
            """,
            (name, description, address, owner_id)
        ).fetchone()

    return vendor


def get_all_vendors():
    with get_connection() as conn:
        vendors = conn.execute(
            """
            SELECT id, name, description, address, owner_id
            FROM vendors
            ORDER BY id
            """
        ).fetchall()

    return vendors


def get_vendor_by_id(vendor_id):
    with get_connection() as conn:
        vendor = conn.execute(
            """
            SELECT id, name, description, address, owner_id
            FROM vendors
            WHERE id = %s
            """,
            (vendor_id,)
        ).fetchone()

    return vendor


def update_vendor(vendor_id, owner_id, name, description, address):
    with get_connection() as conn:
        vendor = conn.execute(
            """
            UPDATE vendors
            SET
                name = COALESCE(%s, name),
                description = COALESCE(%s, description),
                address = COALESCE(%s, address)
            WHERE id = %s AND owner_id = %s
            RETURNING id, name, description, address, owner_id
            """,
            (name, description, address, vendor_id, owner_id)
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
