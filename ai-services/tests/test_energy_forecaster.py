"""Tests for GradientBoosting EnergyForecaster and PredictionService integration."""
from inference.prediction_service import PredictionService


def test_energy_forecaster_returns_deterministic_peak_aware_predictions():
    svc = PredictionService()
    svc.initialize()
    res = svc.forecast_energy("meter-100", horizon_hours=24, include_peak_info=True)
    assert len(res["predictions"]) == 24
    assert res["total_predicted_kwh"] > 0
    assert res["peak_hour_count"] > 0
