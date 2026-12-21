

from fastapi import APIRouter, Depends, HTTPException, Response, Query

from marketplace.schemas.vendors import (
    VendorCreate,
    VendorUpdate,
    VendorResponse
)

from marketplace.services.vendors import (
    create_vendor_service,
    get_vendors_service,
    get_vendor_service,
    update_vendor_service,
    delete_vendor_service
)

from marketplace.api.dependencies import get_current_user


router = APIRouter(prefix="/vendors", tags=["Vendors"])


@router.post("", response_model=VendorResponse, status_code=201)
def create_vendor_endpoint(
    vendor_data: VendorCreate,
    user_id: int = Depends(get_current_user)
):
    return create_vendor_service(vendor_data, user_id)


@router.get("", response_model=list[VendorResponse])
def get_vendors_endpoint(
    city: str | None = Query(default=None, min_length=1, max_length=100),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0)
):
    return get_vendors_service(city, limit, offset)


@router.get("/{vendor_id}", response_model=VendorResponse)
def get_vendor_endpoint(vendor_id: int):
    vendor = get_vendor_service(vendor_id)

    if vendor is None:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    return vendor


@router.patch("/{vendor_id}", response_model=VendorResponse)
def update_vendor_endpoint(
    vendor_id: int,
    vendor_data: VendorUpdate,
    user_id: int = Depends(get_current_user)
):
    result = update_vendor_service(
        vendor_id,
        user_id,
        vendor_data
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


@router.delete("/{vendor_id}", status_code=204)
def delete_vendor_endpoint(
    vendor_id: int,
    user_id: int = Depends(get_current_user)
):
    result = delete_vendor_service(vendor_id, user_id)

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

    return Response(status_code=204)

