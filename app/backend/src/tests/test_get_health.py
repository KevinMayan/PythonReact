def test_get_health(api_client) -> None:
    response = api_client.get("api/v1/health")
    assert response.is_success
    data = response.json()
    assert data["status"] == "healthy"
