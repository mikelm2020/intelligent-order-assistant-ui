class AuthService:
    def __init__(self, api_client):
        self.api = api_client

    def get_current_user(self, api_key: str):
        return self.api.get(
            "/auth/me",
            headers={"Authorization": f"Bearer {api_key}"},
        )
