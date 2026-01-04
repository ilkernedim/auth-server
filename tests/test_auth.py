import pytest

@pytest.mark.asyncio
async def test_register_user(client):
    payload = {"email": "test@example.com", "password": "strongpassword"}
    response = await client.post("/api/v1/auth/register", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == payload["email"]
    assert "id" in data

@pytest.mark.asyncio
async def test_login_success(client):
    
    await client.post("/api/v1/auth/register", json={"email": "test@example.com", "password": "strongpassword"})
    
    payload = {"username": "test@example.com", "password": "strongpassword"}
    response = await client.post("/api/v1/auth/login", data=payload)
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data

@pytest.mark.asyncio
async def test_access_protected_endpoint(client):
    
    await client.post("/api/v1/auth/register", json={"email": "me@example.com", "password": "pass"})
    login_res = await client.post("/api/v1/auth/login", data={"username": "me@example.com", "password": "pass"})
    token = login_res.json()["access_token"]
    
    response = await client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["email"] == "me@example.com"