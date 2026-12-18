

from fastapi import APIRouter, Depends, HTTPException, Query

from marketplace.api.dependencies import get_current_user

from marketplace.schemas.orders import OrderResponse

from marketplace.services.orders import (
    create_order_service,
    get_orders_service,
    get_order_service
)


router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("", response_model=OrderResponse, status_code=201)
def create_order_endpoint(
    user_id: int = Depends(get_current_user)
):
    result = create_order_service(user_id)

    if result == "empty_cart":
        raise HTTPException(
            status_code=400,
            detail="Your cart is empty"
        )

    if result == "insufficient_stock":
        raise HTTPException(
            status_code=409,
            detail="Insufficient product stock"
        )

    if result == "insufficient_balance":
        raise HTTPException(
            status_code=409,
            detail="Insufficient wallet balance"
        )

    return result


@router.get("", response_model=list[OrderResponse])
def get_orders_endpoint(
    search: str | None = Query(
        default=None,
        min_length=1,
        max_length=150
    ),
    user_id: int = Depends(get_current_user)
):
    return get_orders_service(user_id, search)


@router.get("/{order_id}", response_model=OrderResponse)
def get_order_endpoint(
    order_id: int,
    user_id: int = Depends(get_current_user)
):
    order = get_order_service(order_id, user_id)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order

