import httpx


class APIClient:
    def __init__(self, base_url: str, transport=None):
        self.client = httpx.Client(
            base_url=base_url,
            transport=transport,
        )

    def get(self, endpoint: str, headers: dict | None = None):
        response = self.client.get(endpoint, headers=headers)
        response.raise_for_status()
        return response.json()

    def post(self, endpoint: str, json: dict):
        response = self.client.post(endpoint, json=json)
        response.raise_for_status()
        return response.json()

    def put(self, endpoint: str, json: dict):
        response = self.client.put(endpoint, json=json)
        response.raise_for_status()
        return response.json()

    def patch(self, endpoint: str, json: dict):
        response = self.client.patch(endpoint, json=json)
        response.raise_for_status()
        return response.json()

    def delete(self, endpoint: str):
        response = self.client.delete(endpoint)
        response.raise_for_status()

        if response.status_code == 204:
            return None

        return response.json()

    def close(self):
        self.client.close()

    def __enter__(self):
        self.client.__enter__()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.client.__exit__(exc_type, exc_value, traceback)
