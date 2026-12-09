"""Tests for Haversine nearest-neighbor multi-vehicle waste routing."""
from inference.prediction_service import PredictionService


def test_haversine_vrp_orders_nearby_stops_and_computes_real_distance():
    svc = PredictionService()
    svc.initialize()
    bins = [
        {"bin_id": "FAR", "latitude": 17.50, "longitude": 78.60, "fill_level": 90.0},
        {"bin_id": "NEAR", "latitude": 17.386, "longitude": 78.487, "fill_level": 85.0},
    ]
    res = svc.optimize_waste_route(bins=bins, depot_lat=17.385, depot_lon=78.4867, num_vehicles=1)
    assert res["routes"][0]["assigned_bins"] == ["NEAR", "FAR"]
    assert res["total_distance_km"] > 20.0
    assert res["bins_serviced"] == 2
