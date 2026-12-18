
from fastapi import APIRouter, Depends, HTTPException, status

from marketplace.api.dependencies import get_current_user

from marketplace.schemas.cart import (
    CartItemCreate,
    CartItemUpdate,
    CartResponse
)

from marketplace.services.cart import (
    get_cart_service,
    add_cart_item_service,
    update_cart_item_service,
    delete_cart_item_service
)


router = APIRouter(prefix="/cart", tags=["Cart"])


@router.get("", response_model=CartResponse)
def get_cart_endpoint(
    user_id: int = Depends(get_current_user)
):
    return get_cart_service(user_id)


@router.post("/items", status_code=status.HTTP_201_CREATED)
def add_cart_item_endpoint(
    data: CartItemCreate,
    user_id: int = Depends(get_current_user)
):
    result = add_cart_item_service(user_id, data)

    if result == "product_not_found":
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if result == "insufficient_stock":
        raise HTTPException(
            status_code=409,
            detail="Insufficient product stock"
        )

    return {"message": "Product added to cart successfully"}


@router.patch("/items/{item_id}")
def update_cart_item_endpoint(
    item_id: int,
    data: CartItemUpdate,
    user_id: int = Depends(get_current_user)
):
    result = update_cart_item_service(
        user_id,
        item_id,
        data.quantity
    )

    if result == "item_not_found":
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    if result == "insufficient_stock":
        raise HTTPException(
            status_code=409,
            detail="Insufficient product stock"
        )

    return {"message": "Cart item updated successfully"}


@router.delete("/items/{item_id}")
def delete_cart_item_endpoint(
    item_id: int,
    user_id: int = Depends(get_current_user)
):
    result = delete_cart_item_service(user_id, item_id)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    return {"message": "Cart item deleted successfully"}
