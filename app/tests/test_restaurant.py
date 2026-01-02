def get_admin_token(client):
    res = client.post(
        "/auth/login",
        json={
            "email": "admin@example.com",
            "password": "admin123"
        }
    )
    return res.json()["access_token"]


def test_create_restaurant(client):
    token = get_admin_token(client)

    response = client.post(
        "/restaurants/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "name": "Pytest Restaurant",
            "location": "Test City"
        }
    )

    assert response.status_code in [200, 400]
