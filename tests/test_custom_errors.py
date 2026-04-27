from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app


def test_custom_exception_a_handler():
    client = TestClient(app)
    resp = client.get("/demo/a")
    assert resp.status_code == 418
    assert resp.json()["error"] == "CustomExceptionA"


def test_custom_exception_b_handler():
    client = TestClient(app)
    resp = client.get("/demo/b")
    assert resp.status_code == 409
    assert resp.json()["error"] == "CustomExceptionB"

