
from marketplace.connections.database import get_connection


def create_user(name, email, password_hash):
    with get_connection() as conn:
        user = conn.execute(
            """
            INSERT INTO users (name, email, password_hash)
            VALUES (%s, %s, %s)
            RETURNING id, name, email
            """,
            (name, email, password_hash)
        ).fetchone()

    return user

def get_user_by_email(email):
    with get_connection() as conn:
        user = conn.execute(
            """
            SELECT id, name, email, password_hash
            FROM users
            WHERE email = %s
            """,
            (email,)
        ).fetchone()

    return user

def get_user_by_id(user_id):
    with get_connection() as conn:
        user = conn.execute(
            """
            SELECT id, name, email
            FROM users
            WHERE id = %s
            """,
            (user_id,)
        ).fetchone()

    return user


def update_user(user_id, name, email):
    with get_connection() as conn:
        user = conn.execute(
            """
            UPDATE users
            SET
                name = COALESCE(%s, name),
                email = COALESCE(%s, email)
            WHERE id = %s
            RETURNING id, name, email
            """,
            (name, email, user_id)
        ).fetchone()

    return user


def delete_user(user_id):
    with get_connection() as conn:
        user = conn.execute(
            """
            DELETE FROM users
            WHERE id = %s
            RETURNING id
            """,
            (user_id,)
        ).fetchone()

    return user

def get_user_password_hash(user_id):
    with get_connection() as conn:
        user = conn.execute(
            """
            SELECT password_hash
            FROM users
            WHERE id = %s
            """,
            (user_id,)
        ).fetchone()

    return user


def update_user_password(user_id, new_password_hash):
    with get_connection() as conn:
        user = conn.execute(
            """
            UPDATE users
            SET password_hash = %s
            WHERE id = %s
            RETURNING id
            """,
            (new_password_hash, user_id)
        ).fetchone()

    return user