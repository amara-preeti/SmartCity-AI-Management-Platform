"""API tests for AI microservice endpoints."""
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_root_and_health():
    res = client.get("/")
    assert res.status_code == 200
    assert "version" in res.json()

    res_health = client.get("/health")
    assert res_health.status_code == 200
    assert res_health.json()["status"] == "healthy"


def test_models_endpoint():
    res = client.get("/models")
    assert res.status_code == 200
    data = res.json()
    assert "models" in data
    assert len(data["models"]) > 0


def test_predict_traffic_endpoint():
    payload = {
        "location_id": "downtown-hub",
        "hours_ahead": 6,
        "weather_condition": "rainy"
    }
    res = client.post("/predict/traffic", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["location_id"] == "downtown-hub"
    assert len(data["predictions"]) == 6


def test_classify_complaint_endpoint():
    payload = {
        "complaint_text": "Massive water pipe burst in front of house"
    }
    res = client.post("/predict/classify-complaint", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["category"] == "water_supply"
    assert data["confidence"] > 0.5


def test_dashboard_summary_endpoint():
    res = client.get("/dashboard/summary")
    assert res.status_code == 200
    data = res.json()
    assert "current_congestion_score" in data
    assert "ai_models_active" in data
