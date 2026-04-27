from __future__ import annotations

import pytest
from faker import Faker
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.mark.asyncio
async def test_create_user_201_and_response_shape():
    faker = Faker()
    payload = {"username": faker.user_name(), "age": faker.random_int(min=0, max=120)}

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        resp = await client.post("/users", json=payload)

    assert resp.status_code == 201
    data = resp.json()
    assert set(data.keys()) == {"id", "username", "age"}
    assert isinstance(data["id"], int)
    assert data["username"] == payload["username"]
    assert data["age"] == payload["age"]


@pytest.mark.asyncio
async def test_get_existing_user_200():
    faker = Faker()
    payload = {"username": faker.user_name(), "age": faker.random_int(min=0, max=120)}

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        create = await client.post("/users", json=payload)
        user_id = create.json()["id"]
        resp = await client.get(f"/users/{user_id}")

    assert resp.status_code == 200
    assert resp.json()["id"] == user_id


@pytest.mark.asyncio
async def test_get_missing_user_404():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        resp = await client.get("/users/999999")
    assert resp.status_code == 404
    assert resp.json()["detail"] == "User not found"


@pytest.mark.asyncio
async def test_delete_existing_user_204():
    faker = Faker()
    payload = {"username": faker.user_name(), "age": faker.random_int(min=0, max=120)}

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        create = await client.post("/users", json=payload)
        user_id = create.json()["id"]
        resp = await client.delete(f"/users/{user_id}")

    assert resp.status_code == 204
    assert resp.content in (b"", None) or resp.text == ""


@pytest.mark.asyncio
async def test_delete_same_user_twice_404():
    faker = Faker()
    payload = {"username": faker.user_name(), "age": faker.random_int(min=0, max=120)}

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        create = await client.post("/users", json=payload)
        user_id = create.json()["id"]
        first = await client.delete(f"/users/{user_id}")
        second = await client.delete(f"/users/{user_id}")

    assert first.status_code == 204
    assert second.status_code == 404
    assert second.json()["detail"] == "User not found"

