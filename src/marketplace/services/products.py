


from marketplace.repositories.products import (
    create_product,
    get_all_products,
    get_product_by_id,
    get_products_by_vendor_id,
    update_product,
    delete_product
)

from marketplace.repositories.vendors import get_vendor_by_id


def product_to_dict(product):
    return {
        "id": product[0],
        "vendor_id": product[1],
        "name": product[2],
        "description": product[3],
        "price": product[4],
        "stock": product[5],
        "rating": product[6]
    }


def create_product_service(vendor_id, product_data, user_id):
    vendor = get_vendor_by_id(vendor_id)

    if vendor is None:
        return "not_found"

    if vendor[4] != user_id:
        return "forbidden"

    product = create_product(
        vendor_id,
        product_data.name,
        product_data.description,
        product_data.price,
        product_data.stock
    )

    return product_to_dict(product)



def get_products_service(
    search=None,
    min_price=None,
    max_price=None,
    min_rating=None,
    max_rating=None,
    city=None,
    sort_by="newest",
    sort_order="desc",
    limit=20,
    offset=0
):
    products = get_all_products(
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

    return [
        product_to_dict(product)
        for product in products
    ]

    products = get_all_products(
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

    return [
        product_to_dict(product)
        for product in products
    ]


def get_product_service(product_id):
    product = get_product_by_id(product_id)

    if product is None:
        return None

    return product_to_dict(product)


def get_vendor_products_service(vendor_id):
    vendor = get_vendor_by_id(vendor_id)

    if vendor is None:
        return None

    products = get_products_by_vendor_id(vendor_id)

    return [
        product_to_dict(product)
        for product in products
    ]


def update_product_service(product_id, user_id, product_data):
    product = get_product_by_id(product_id)

    if product is None:
        return "not_found"

    vendor = get_vendor_by_id(product[1])

    if vendor is None:
        return "not_found"

    if vendor[4] != user_id:
        return "forbidden"

    updates = product_data.model_dump(exclude_unset=True)

    if any(
        updates.get(field) is None
        for field in ("name", "price", "stock")
        if field in updates
    ):
        return "invalid_update"

    if not updates:
        return product_to_dict(product)

    updated_product = update_product(product_id, updates)

    return product_to_dict(updated_product)


def delete_product_service(product_id, user_id):
    product = get_product_by_id(product_id)

    if product is None:
        return "not_found"

    vendor = get_vendor_by_id(product[1])

    if vendor is None:
        return "not_found"

    if vendor[4] != user_id:
        return "forbidden"

    delete_product(product_id)

    return "success"


