"""Unit tests for AnomalyDetector feature engineering and validation."""
import inspect
import pytest

from models.anomaly_detector import AnomalyDetector


def test_invalid_meter_type_raises():
    with pytest.raises(ValueError, match="meter_type"):
        AnomalyDetector(meter_type="gas")


def test_rolling_features_has_no_mutable_default():
    sig = inspect.signature(AnomalyDetector._add_rolling_features)
    assert sig.parameters["windows"].default is None


def test_mismatched_timestamps_raises_value_error():
    detector = AnomalyDetector(meter_type="water")
    with pytest.raises(ValueError, match="timestamps length"):
        detector._build_feature_matrix(
            readings=[10.0, 11.0, 12.0],
            timestamps=["2026-01-01T00:00:00"],
        )


def test_train_and_detect_spike_anomaly():
    detector = AnomalyDetector(meter_type="water", random_state=42)
    summary = detector.train(n_days=7)
    assert summary["n_samples"] == 7 * 24

    readings = [80.0] * 12 + [950.0] + [82.0] * 5
    results = detector.detect(readings)
    assert len(results) == len(readings)
    assert results[12].is_anomaly is True
