class CustomerService:
    def __init__(self, api_client):
        self.api = api_client

    def list_customers(self):
        return self.api.get("/customers")

    def get_customer(self, customer_id: int):
        return self.api.get(f"/customers/{customer_id}")

    def create_customer(self, data: dict):
        return self.api.post(
            "/customers",
            json=data,
        )

    def update_customer(self, customer_id: int, data: dict):
        return self.api.patch(
            f"/customers/{customer_id}",
            json=data,
        )

    def delete_customer(self, customer_id: int):
        return self.api.delete(f"/customers/{customer_id}")
