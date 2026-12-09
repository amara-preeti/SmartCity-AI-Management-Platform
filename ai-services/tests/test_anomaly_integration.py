"""Tests verifying PredictionService uses IsolationForest AnomalyDetector."""
from inference.prediction_service import PredictionService


def test_prediction_service_detects_spike_via_isolation_forest():
    svc = PredictionService()
    svc.initialize()
    assert "water" in svc._anomaly_models
    assert "energy" in svc._anomaly_models

    readings = [80.0] * 12 + [1200.0] + [81.0] * 4
    res = svc.detect_anomalies(readings=readings, meter_type="water")
    assert res["anomaly_count"] >= 1
    assert any(a["value"] == 1200.0 for a in res["anomalies"])
