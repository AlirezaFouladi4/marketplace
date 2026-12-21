


from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, Response, Query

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



@router.get(
    "/products",
    response_model=list[ProductResponse]
)
def get_products_endpoint(
    search: str | None = Query(default=None, min_length=1, max_length=150),
    min_price: Decimal | None = Query(default=None, ge=0),
    max_price: Decimal | None = Query(default=None, ge=0),
    min_rating: Decimal | None = Query(default=None, ge=0, le=5),
    max_rating: Decimal | None = Query(default=None, ge=0, le=5),
    city: str | None = Query(default=None, min_length=1, max_length=100),
    sort_by: str = Query(
        default="newest",
        pattern="^(newest|price|sales)$"
    ),
    sort_order: str = Query(
        default="desc",
        pattern="^(asc|desc)$"
    ),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0)
):
    if (
        min_price is not None
        and max_price is not None
        and min_price > max_price
    ):
        raise HTTPException(
            status_code=422,
            detail="min_price cannot be greater than max_price"
        )

    if (
        min_rating is not None
        and max_rating is not None
        and min_rating > max_rating
    ):
        raise HTTPException(
            status_code=422,
            detail="min_rating cannot be greater than max_rating"
        )

    return get_products_service(
        search,
        min_price,
        max_price,
        min_rating,
        max_rating,
        city,
        sort_by,
        sort_order,
        limit,
        offset
    )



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


@router.get(
    "/vendors/{vendor_id}/products",
    response_model=list[ProductResponse]
)
def get_vendor_products_endpoint(
    vendor_id: int,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0)
):
    products = get_vendor_products_service(vendor_id, limit, offset)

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


