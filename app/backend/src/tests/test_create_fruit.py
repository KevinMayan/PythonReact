def test_create_fruit(api_client) -> None:

    response = api_client.post(
            "/api/v1/fruits",
            json={"name" : "watermelon"},
    )
    assert response.is_success

    data = response.json()

    assert data[name] == "watermelon"

    assert "id" in data
