
from fastapi import APIRouter, Depends, HTTPException, Response

from marketplace.schemas.products import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)

from marketplace.services.products import (
    create_product_service,
    get_products_service,
    get_product_service,
    get_vendor_products_service,
    update_product_service,
    delete_product_service
)

from marketplace.api.dependencies import get_current_user


router = APIRouter(tags=["Products"])


# Create Product
@router.post(
    "/vendors/{vendor_id}/products",
    response_model=ProductResponse,
    status_code=201
)
def create_product_endpoint(
    vendor_id: int,
    product_data: ProductCreate,
    user_id: int = Depends(get_current_user)
):
    result = create_product_service(
        vendor_id,
        product_data,
        user_id
    )

    if result == "not_found":
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    if result == "forbidden":
        raise HTTPException(
            status_code=403,
            detail="You are not the owner of this vendor"
        )

    return result


# Get All Products
@router.get(
    "/products",
    response_model=list[ProductResponse]
)
def get_products_endpoint():
    return get_products_service()


# Get Product By ID
@router.get(
    "/products/{product_id}",
    response_model=ProductResponse
)
def get_product_endpoint(product_id: int):
    product = get_product_service(product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


# Get Products By Vendor
@router.get(
    "/vendors/{vendor_id}/products",
    response_model=list[ProductResponse]
)
def get_vendor_products_endpoint(vendor_id: int):
    products = get_vendor_products_service(vendor_id)

    if products is None:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    return products


@router.patch(
    "/products/{product_id}",
    response_model=ProductResponse
)
def update_product_endpoint(
    product_id: int,
    product_data: ProductUpdate,
    user_id: int = Depends(get_current_user)
):
    result = update_product_service(
        product_id,
        user_id,
        product_data
    )

    if result == "not_found":
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if result == "forbidden":
        raise HTTPException(
            status_code=403,
            detail="You are not the owner of this product"
        )
    if result == "invalid_update":
        raise HTTPException(
        status_code=422,
        detail="Name, price and stock cannot be null"
    )
    return result


@router.delete(
    "/products/{product_id}",
    status_code=204
)
def delete_product_endpoint(
    product_id: int,
    user_id: int = Depends(get_current_user)
):
    result = delete_product_service(product_id, user_id)

    if result == "not_found":
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if result == "forbidden":
        raise HTTPException(
            status_code=403,
            detail="You are not the owner of this product"
        )

    return Response(status_code=204)
