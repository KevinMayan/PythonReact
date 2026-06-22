import pytest
import httpx

class APIClient:
    def __init__(self):
        self.base_url = "http://localhost:8000"
        self.client = httpx.Client(
                base_url=self.base_url,
                headers={
                    "accept": "application/json",
                    "Content-Type": "application/json"
                }
        )
    def get(self, path, **kwargs):
        return self.client.get(path, **kwargs)
    def post(self, path, **kwargs):
        return self.client.post(path, **kwargs)
    def close(self):
        self.client.close()

@pytest.fixture
def api_client() -> APIClient:
    client = APIClient()
    yield client
    client.close()
