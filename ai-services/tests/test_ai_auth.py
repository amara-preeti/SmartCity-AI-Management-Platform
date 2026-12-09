"""Tests for optional X-API-Key protection on AI inference and admin routes."""
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_api_key_enforced_when_configured(monkeypatch):
    monkeypatch.setenv("AI_SERVICE_API_KEY", "super-secret-ai-key")

    assert client.get("/health").status_code == 200

    res_unauth = client.post(
        "/predict/traffic",
        json={"location_id": "zone-1", "hours_ahead": 2, "weather_condition": "sunny"},
    )
    assert res_unauth.status_code == 401

    res_retrain = client.post("/admin/retrain/traffic")
    assert res_retrain.status_code == 401

    res_ok = client.post(
        "/predict/traffic",
        headers={"X-API-Key": "super-secret-ai-key"},
        json={"location_id": "zone-1", "hours_ahead": 2, "weather_condition": "sunny"},
    )
    assert res_ok.status_code == 200
