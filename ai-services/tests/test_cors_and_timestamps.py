"""Tests for AI service CORS configuration and timezone-aware UTC timestamps."""
from datetime import datetime
from fastapi.testclient import TestClient

from main import app, _allowed_origins
from inference.prediction_service import PredictionService

client = TestClient(app)


def test_cors_disallows_wildcard_with_credentials():
    assert "*" not in _allowed_origins
    res = client.options(
        "/health",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "GET",
        },
    )
    assert res.status_code == 200
    assert res.headers.get("access-control-allow-origin") == "http://localhost:5173"


def test_utc_timestamps_are_timezone_aware():
    res = client.get("/health")
    assert res.status_code == 200
    parsed = datetime.fromisoformat(res.json()["timestamp"])
    assert parsed.tzinfo is not None

    svc = PredictionService()
    svc.initialize()
    forecast = svc.get_traffic_forecast("zone-1", hours_ahead=2)
    assert datetime.fromisoformat(forecast[0]["timestamp"]).tzinfo is not None
    energy = svc.forecast_energy("meter-1", horizon_hours=2)
    assert datetime.fromisoformat(energy["predictions"][0]["timestamp"]).tzinfo is not None
