
from locust import HttpUser, task, between


class MarketplaceUser(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def view_products(self):
        self.client.get("/v1/products")

    @task(1)
    def view_vendors(self):
        self.client.get("/v1/vendors")
