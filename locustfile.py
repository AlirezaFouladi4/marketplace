import os

from locust import HttpUser, task, between


class MarketplaceUser(HttpUser):
    wait_time = between(1, 2)

    def on_start(self):
        token = os.getenv("LOCUST_TOKEN")

        if token:
            self.client.headers.update({
                "Authorization": f"Bearer {token}"
            })

        self.product_id = int(os.getenv("LOCUST_PRODUCT_ID", "1"))
        self.vendor_id = int(os.getenv("LOCUST_VENDOR_ID", "1"))
        self.city = os.getenv("LOCUST_CITY")

    @task(8)
    def view_products(self):
        self.client.get(
            "/v1/products",
            name="Products - List"
        )

    @task(4)
    def search_products(self):
        self.client.get(
            "/v1/products",
            params={"search": "Load Test Product"},
            name="Products - Search"
        )

    @task(3)
    def filter_products_by_price(self):
        self.client.get(
            "/v1/products",
            params={
                "min_price": 0,
                "max_price": 1000000
            },
            name="Products - Price Filter"
        )

    @task(3)
    def filter_products_by_rating(self):
        self.client.get(
            "/v1/products",
            params={
                "min_rating": 0,
                "max_rating": 5
            },
            name="Products - Rating Filter"
        )

    @task(3)
    def sort_products_by_price(self):
        self.client.get(
            "/v1/products",
            params={
                "sort_by": "price",
                "sort_order": "asc"
            },
            name="Products - Sort By Price"
        )

    @task(3)
    def sort_products_by_sales(self):
        self.client.get(
            "/v1/products",
            params={
                "sort_by": "sales",
                "sort_order": "desc"
            },
            name="Products - Sort By Sales"
        )

    @task(2)
    def filter_products_by_city(self):
        if self.city:
            self.client.get(
                "/v1/products",
                params={"city": self.city},
                name="Products - City Filter"
            )

    @task(3)
    def view_product_details(self):
        self.client.get(
            f"/v1/products/{self.product_id}",
            name="Products - Details"
        )

    @task(4)
    def view_vendors(self):
        self.client.get(
            "/v1/vendors",
            name="Vendors - List"
        )

    @task(2)
    def view_vendor_details(self):
        self.client.get(
            f"/v1/vendors/{self.vendor_id}",
            name="Vendors - Details"
        )

    @task(3)
    def view_vendor_products(self):
        self.client.get(
            f"/v1/vendors/{self.vendor_id}/products",
            name="Vendors - Products"
        )

    @task(3)
    def view_user_profile(self):
        if self.client.headers.get("Authorization"):
            self.client.get(
                "/v1/users/me",
                name="Users - Profile"
            )

    @task(2)
    def view_cart(self):
        if self.client.headers.get("Authorization"):
            self.client.get(
                "/v1/cart",
                name="Cart - View"
            )

    @task(2)
    def view_wallet(self):
        if self.client.headers.get("Authorization"):
            self.client.get(
                "/v1/wallet",
                name="Wallet - View"
            )

    @task(2)
    def view_wallet_transactions(self):
        if self.client.headers.get("Authorization"):
            self.client.get(
                "/v1/wallet/transactions",
                name="Wallet - Transactions"
            )

    @task(3)
    def view_orders(self):
        if self.client.headers.get("Authorization"):
            self.client.get(
                "/v1/orders",
                name="Orders - List"
            )

    @task(2)
    def search_orders(self):
        if self.client.headers.get("Authorization"):
            self.client.get(
                "/v1/orders",
                params={"search": "honey"},
                name="Orders - Search"
            )

