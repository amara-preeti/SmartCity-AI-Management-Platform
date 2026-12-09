"""Tests for /predict/anomalies request validation."""
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_mismatched_timestamps_returns_422():
    res = client.post(
        "/predict/anomalies",
        json={
            "meter_id": "m-1",
            "meter_type": "water",
            "readings": [10.0] * 10,
            "timestamps": ["2026-01-01T00:00:00"],
        },
    )
    assert res.status_code == 422
