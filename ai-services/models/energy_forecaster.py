"""GradientBoosting Energy Demand Forecaster."""
from __future__ import annotations

import math
from datetime import datetime, timedelta
from typing import Dict, List
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor


class EnergyForecaster:
    """Predicts hourly energy consumption (kWh) using GradientBoostingRegressor."""

    def __init__(self, random_state: int = 42):
        self.random_state = random_state
        self._model = GradientBoostingRegressor(
            n_estimators=80, max_depth=4, random_state=random_state
        )
        self._is_trained = False

    @staticmethod
    def _features(hour: int, day_of_week: int, month: int) -> List[float]:
        is_weekend = float(day_of_week >= 5)
        is_peak = float((18 <= hour <= 22) or (9 <= hour <= 12))
        return [
            float(hour),
            float(day_of_week),
            is_weekend,
            is_peak,
            math.sin(2.0 * math.pi * hour / 24.0),
            math.cos(2.0 * math.pi * hour / 24.0),
            float(month),
        ]

    def train(self, n_days: int = 45) -> None:
        rng = np.random.RandomState(self.random_state)
        X, y = [], []
        start = datetime(2025, 1, 1)
        for day in range(n_days):
            dt = start + timedelta(days=day)
            weekend_scale = 0.8 if dt.weekday() >= 5 else 1.0
            for hour in range(24):
                is_peak = (18 <= hour <= 22) or (9 <= hour <= 12)
                base = (220.0 if is_peak else 110.0) * weekend_scale
                kwh = max(20.0, base + float(rng.normal(0.0, 8.0)))
                X.append(self._features(hour, dt.weekday(), dt.month))
                y.append(kwh)
        self._model.fit(np.array(X), np.array(y))
        self._is_trained = True

    def forecast(self, now: datetime, horizon_hours: int) -> List[Dict[str, object]]:
        if not self._is_trained:
            self.train()
        feats = []
        times = []
        for h in range(1, horizon_hours + 1):
            future = now + timedelta(hours=h)
            times.append((h, future))
            feats.append(self._features(future.hour, future.weekday(), future.month))
        preds = self._model.predict(np.array(feats))
        results: List[Dict[str, object]] = []
        for (h, future), kwh in zip(times, preds):
            is_peak = (18 <= future.hour <= 22) or (9 <= future.hour <= 12)
            results.append({
                "timestamp": future.isoformat(),
                "hour": h,
                "predicted_kwh": round(float(max(10.0, kwh)), 2),
                "is_peak_hour": is_peak,
            })
        return results
