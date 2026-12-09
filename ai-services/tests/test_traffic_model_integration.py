"""Tests verifying PredictionService uses trained TrafficForecaster ML model."""
from inference.prediction_service import PredictionService


def test_prediction_service_uses_trained_random_forest_deterministically():
    svc = PredictionService()
    svc.initialize()
    assert svc._traffic_model is not None
    assert svc._traffic_model._is_trained is True

    run1 = svc.get_traffic_forecast("hub-1", hours_ahead=6, weather_condition="rainy")
    run2 = svc.get_traffic_forecast("hub-1", hours_ahead=6, weather_condition="rainy")
    assert [p["congestion_score"] for p in run1] == [p["congestion_score"] for p in run2]
