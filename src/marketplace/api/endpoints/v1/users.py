

from fastapi import APIRouter, Depends, HTTPException, Response
from psycopg.errors import UniqueViolation
from fastapi import Request
from marketplace.utils.rate_limit import limiter

from marketplace.schemas.users import (
    UserCreate,
    UserResponse,
    UserUpdate,
    LoginRequest,
    TokenResponse,
    PasswordUpdate
)

from marketplace.services.users import (
    register_user,
    login_user,
    get_user_service,
    update_user_service,
    delete_user_service,
    change_password_service
)

from marketplace.api.dependencies import get_current_user


router = APIRouter(prefix="/users", tags=["Users"])

auth_router = APIRouter(prefix="/auth", tags=["Authentication"])



@router.post("", response_model=UserResponse, status_code=201)
def create_user_endpoint(user_data: UserCreate):
    try:
        return register_user(user_data)

    except UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail="This email is already registered"
        )



@router.get("/me", response_model=UserResponse)
def get_me(user_id: int = Depends(get_current_user)):
    user = get_user_service(user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user



@router.patch("/me", response_model=UserResponse)
def update_me(
    user_data: UserUpdate,
    user_id: int = Depends(get_current_user)
):
    try:
        user = update_user_service(user_id, user_data)

        if user is None:
            raise HTTPException(
                status_code=400,
                detail="No update data provided or user not found"
            )

        return user

    except UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail="This email is already registered"
        )



@router.delete("/me", status_code=204)
def delete_me(user_id: int = Depends(get_current_user)):
    user = delete_user_service(user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return Response(status_code=204)



@auth_router.post("/login", response_model=TokenResponse)
@limiter.limit("5/minute")
def login_endpoint(request: Request, user_data: LoginRequest):
    token = login_user(user_data.email, user_data.password)

    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    return token

@router.patch("/me/password", status_code=204)
def change_password(
    password_data: PasswordUpdate,
    user_id: int = Depends(get_current_user)
):
    result = change_password_service(
        user_id,
        password_data.current_password,
        password_data.new_password
    )

    if result == "not_found":
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if result == "invalid_password":
        raise HTTPException(
            status_code=400,
            detail="Current password is incorrect"
        )

    return Response(status_code=204)