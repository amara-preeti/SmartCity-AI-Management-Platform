"""Unit tests for AI PredictionService and SampleDataProvider."""
from inference.prediction_service import PredictionService
from data.sample_data import SampleDataProvider


def test_prediction_service_initialization():
    svc = PredictionService()
    svc.initialize()
    assert svc.initialized is True
    assert len(svc.loaded_models()) >= 5
    info = svc.model_info()
    assert len(info) >= 5
    assert info[0]["status"] == "active"


def test_traffic_forecasting():
    svc = PredictionService()
    svc.initialize()
    res = svc.get_traffic_forecast(location_id="zone-1", hours_ahead=12, weather_condition="sunny")
    assert len(res) == 12
    for pred in res:
        assert "congestion_score" in pred
        assert 0 <= pred["congestion_score"] <= 100
        assert pred["predicted_speed_kmh"] > 0


def test_anomaly_detection():
    svc = PredictionService()
    svc.initialize()
    # Baseline with one major outlier
    readings = [10.0, 10.2, 9.8, 10.1, 10.0, 9.9, 10.3, 100.0, 10.1]
    res = svc.detect_anomalies(readings=readings, meter_type="water")
    assert res["anomaly_count"] >= 1
    assert res["anomalies"][0]["is_anomaly"] is True
    assert res["anomalies"][0]["value"] == 100.0


def test_complaint_classification():
    svc = PredictionService()
    svc.initialize()
    res_water = svc.classify_complaint("Major water leak and broken pipe flooding street")
    assert res_water["category"] == "water_supply"

    res_elec = svc.classify_complaint("Street light not working and sparking wire")
    assert res_elec["category"] == "electricity"

    res_waste = svc.classify_complaint("Overflowing garbage bin and bad smell")
    assert res_waste["category"] == "waste_management"


def test_sample_data_provider():
    provider = SampleDataProvider()
    readings = provider.get_sample_readings("water", n=20)
    assert len(readings) == 20
    assert all(r > 0 for r in readings)

    bins = provider.get_sample_bins(n=10)
    assert len(bins) == 10
    assert "fill_level_pct" in bins[0]
