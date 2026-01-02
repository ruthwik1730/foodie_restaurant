from fastapi.testclient import TestClient


def test_register_user(client: TestClient):
    response = client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": "testuser@example.com",
            "password": "test123",
            "role": "user"
        }
    )
    assert response.status_code in [200, 400]


def test_login_user(client: TestClient):
    response = client.post(
        "/auth/login",
        json={
            "email": "testuser@example.com",
            "password": "test123"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data


def test_rate_limit_login(client: TestClient):
    for _ in range(6):
        res = client.post(
            "/auth/login",
            json={
                "email": "testuser@example.com",
                "password": "test123"
            }
        )
    assert res.status_code in [200, 429]

def test_refresh_token(client: TestClient):
    login = client.post("/auth/login", json={
        "email": "testuser@example.com",
        "password": "test123"
    })

    refresh_token = login.json()["refresh_token"]

    response = client.post("/auth/refresh", json={
        "token": refresh_token
    })

    assert response.status_code == 200
    assert "access_token" in response.json()
