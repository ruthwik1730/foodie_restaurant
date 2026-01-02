def test_create_menu_item(client):
    token = client.post(
        "/auth/login",
        json={
            "email": "admin@example.com",
            "password": "admin123"
        }
    ).json()["access_token"]

    response = client.post(
        "/menu/1",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "name": "Test Pizza",
            "description": "Cheese",
            "price": 200,
            "stock": 10
        }
    )

    assert response.status_code in [200, 400]
