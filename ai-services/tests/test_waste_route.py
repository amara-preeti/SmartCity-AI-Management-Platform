"""Tests for waste collection route optimization API and service contract."""
from fastapi.testclient import TestClient

from inference.prediction_service import PredictionService
from main import app

client = TestClient(app)


def test_optimize_waste_route_accepts_fill_level_key():
    svc = PredictionService()
    svc.initialize()
    bins = [
        {"bin_id": "BIN-1", "latitude": 17.39, "longitude": 78.48, "fill_level": 85.0},
        {"bin_id": "BIN-2", "latitude": 17.40, "longitude": 78.49, "fill_level": 25.0},
    ]
    result = svc.optimize_waste_route(bins=bins, depot_lat=17.385, depot_lon=78.4867, num_vehicles=2)
    assert result["bins_serviced"] == 1
    assert result["total_bins_serviced"] == 1
    assert result["estimated_duration_minutes"] >= 0
    assert result["routes"][0]["assigned_bins"] == ["BIN-1"]


def test_predict_waste_route_endpoint():
    payload = {
        "depot_lat": 17.385,
        "depot_lon": 78.4867,
        "num_vehicles": 2,
        "bins": [
            {"bin_id": "B-101", "latitude": 17.391, "longitude": 78.481, "fill_level": 90.0},
            {"bin_id": "B-102", "latitude": 17.395, "longitude": 78.485, "fill_level": 72.5},
            {"bin_id": "B-103", "latitude": 17.399, "longitude": 78.489, "fill_level": 15.0},
        ],
    }
    res = client.post("/predict/waste-route", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["bins_serviced"] == 2
    assert data["estimated_duration_minutes"] > 0
    assert len(data["routes"]) == 2
