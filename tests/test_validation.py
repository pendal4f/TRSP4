from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app


def test_validate_user_success():
    client = TestClient(app)
    payload = {
        "username": "alice",
        "age": 19,
        "email": "alice@example.com",
        "password": "password1",
    }
    resp = client.post("/validate-user", json=payload)
    assert resp.status_code == 200
    assert resp.json()["ok"] is True


def test_validate_user_error():
    client = TestClient(app)
    payload = {
        "username": "alice",
        "age": 10,
        "email": "not-an-email",
        "password": "short",
    }
    resp = client.post("/validate-user", json=payload)
    assert resp.status_code == 422

