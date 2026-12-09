"""Ensure TrafficForecaster inference emits no sklearn feature-name warnings."""
import warnings
from models.traffic_forecaster import TrafficForecaster


def test_predict_single_emits_no_feature_name_warning():
    forecaster = TrafficForecaster(n_estimators=20, max_depth=6, random_state=42)
    forecaster.train()
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        score = forecaster.predict_single(hour=9, day_of_week=1, weather_code=0, month=6)
    assert 0.0 <= score <= 100.0
    user_warnings = [w for w in caught if issubclass(w.category, UserWarning)]
    assert user_warnings == []
