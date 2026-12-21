

from marketplace.repositories.vendors import (
    create_vendor,
    get_all_vendors,
    get_vendor_by_id,
    update_vendor,
    delete_vendor
)


def vendor_to_dict(vendor):
    return {
        "id": vendor[0],
        "name": vendor[1],
        "description": vendor[2],
        "address": vendor[3],
        "owner_id": vendor[4],
        "city": vendor[5]
    }


def create_vendor_service(vendor_data, owner_id):
    vendor = create_vendor(
        vendor_data.name,
        vendor_data.description,
        vendor_data.address,
        owner_id,
        vendor_data.city
    )

    return vendor_to_dict(vendor)


def get_vendors_service(city=None, limit=20, offset=0):
    vendors = get_all_vendors(city, limit, offset)

    return [
        vendor_to_dict(vendor)
        for vendor in vendors
    ]


def get_vendor_service(vendor_id):
    vendor = get_vendor_by_id(vendor_id)

    if vendor is None:
        return None

    return vendor_to_dict(vendor)


def update_vendor_service(vendor_id, owner_id, vendor_data):
    vendor = get_vendor_by_id(vendor_id)

    if vendor is None:
        return "not_found"

    if vendor[4] != owner_id:
        return "forbidden"

    updates = vendor_data.model_dump(exclude_unset=True)

    updated_vendor = update_vendor(
        vendor_id,
        owner_id,
        updates.get("name"),
        updates.get("description"),
        updates.get("address"),
        updates.get("city")
    )

    return vendor_to_dict(updated_vendor)


def delete_vendor_service(vendor_id, owner_id):
    vendor = get_vendor_by_id(vendor_id)

    if vendor is None:
        return "not_found"

    if vendor[4] != owner_id:
        return "forbidden"

    delete_vendor(vendor_id, owner_id)

    return "success"

