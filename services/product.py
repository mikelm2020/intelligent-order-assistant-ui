class ProductService:
    def __init__(self, api_client):
        self.api = api_client

    def list_products(self):
        return self.api.get("/products")

    def get_product(self, product_id: int):
        return self.api.get(f"/products/{product_id}")

    def create_product(self, data: dict):
        return self.api.post(
            "/products",
            json=data,
        )

    def update_product(self, product_id: int, data: dict):
        return self.api.patch(
            f"/products/{product_id}",
            json=data,
        )

    def delete_product(self, product_id: int):
        return self.api.delete(f"/products/{product_id}")
