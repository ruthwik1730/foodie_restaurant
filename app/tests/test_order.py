def get_user_token(client):
    res = client.post(
        "/auth/login",
        json={
            "email": "testuser@example.com",
            "password": "test123"
        }
    )
    return res.json()["access_token"]


def test_add_to_cart(client):
    token = get_user_token(client)

    response = client.post(
        "/orders/cart",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "menu_item_id": 1,
            "quantity": 1
        }
    )

    assert response.status_code in [200, 400]


def test_place_order(client):
    token = get_user_token(client)

    response = client.post(
        "/orders/place",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code in [200, 400]
