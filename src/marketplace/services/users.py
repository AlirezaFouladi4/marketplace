
from pwdlib import PasswordHash

from marketplace.repositories.users import (
    create_user,
    get_user_by_email,
    get_user_by_id,
    update_user,
    delete_user,
    get_user_password_hash,
    update_user_password
)

import os 
import jwt 

from datetime import datetime, timedelta, timezone


password_hash = PasswordHash.recommended()


def register_user(user_data):
    hashed_password = password_hash.hash(user_data.password)

    user = create_user(
        user_data.name,
        user_data.email,
        hashed_password
    )

    return {
        "id": user[0],
        "name": user[1],
        "email": user[2]
    }

def login_user(email, password):
    user = get_user_by_email(email)

    if user is None:
        return None

    if not password_hash.verify(password, user[3]):
        return None

    secret_key = os.getenv("JWT_SECRET_KEY")

    payload = {
        "sub": str(user[0]),
        "exp": datetime.now(timezone.utc) + timedelta(minutes=30)
    }

    token = jwt.encode(
        payload,
        secret_key,
        algorithm="HS256"
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }

def get_user_service(user_id):
    user = get_user_by_id(user_id)

    if user is None:
        return None

    return {
        "id": user[0],
        "name": user[1],
        "email": user[2]
    }


def update_user_service(user_id, user_data):
    if user_data.name is None and user_data.email is None:
        return None

    user = update_user(
        user_id,
        user_data.name,
        user_data.email
    )

    if user is None:
        return None

    return {
        "id": user[0],
        "name": user[1],
        "email": user[2]
    }


def delete_user_service(user_id):
    return delete_user(user_id)

def change_password_service(user_id, current_password, new_password):
    user = get_user_password_hash(user_id)

    if user is None:
        return "not_found"

    if not password_hash.verify(current_password, user[0]):
        return "invalid_password"

    new_password_hash = password_hash.hash(new_password)

    update_user_password(user_id, new_password_hash)

    return "success"