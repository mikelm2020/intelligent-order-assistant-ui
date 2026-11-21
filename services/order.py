class OrderService:
    def __init__(self, api_client):
        self.api = api_client

    def list_orders(self):
        return self.api.get("/orders")

    def get_order(self, order_id: int):
        return self.api.get(f"/orders/{order_id}")

    def create_order(self, data: dict):
        return self.api.post(
            "/orders",
            json=data,
        )

    def cancel_order(self, order_id: int):
        return self.api.post(
            f"/orders/{order_id}/cancel",
        )

    def confirm_order(self, order_id: int):
        return self.api.post(
            f"/orders/{order_id}/confirm",
        )
