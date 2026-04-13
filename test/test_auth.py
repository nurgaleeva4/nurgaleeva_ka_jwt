import pytest
from httpx import AsyncClient

pytestmark = pytest.mark.anyio


async def test_register_user(client: AsyncClient):
    response = await client.post(
        "/users/",
        json={"email": "newuser@example.com", "password": "pass123", "is_active": True}
    )
    assert response.status_code == 200
    assert response.json()["email"] == "newuser@example.com"


async def test_login_success(client: AsyncClient, test_user):
    response = await client.post(
        "/token",
        data={"username": "test@example.com", "password": "testpass123"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


async def test_login_invalid_password(client: AsyncClient, test_user):
    response = await client.post(
        "/token",
        data={"username": "test@example.com", "password": "wrongpass"}
    )
    assert response.status_code == 401


async def test_protected_route_with_token(client: AsyncClient, test_user):
    login_response = await client.post(
        "/token",
        data={"username": "test@example.com", "password": "testpass123"}
    )
    token = login_response.json()["access_token"]

    response = await client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"


async def test_protected_route_without_token(client: AsyncClient):
    response = await client.get("/users/me")
    assert response.status_code == 401