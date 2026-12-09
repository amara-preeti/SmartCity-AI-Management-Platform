"""
Traffic Peak-Hour Prediction Model
===================================
Uses RandomForestRegressor to predict congestion scores (0-100) based on
time-of-day, day-of-week, and weather features.

Features:
- Complete training pipeline with synthetic data generation
- Cross-validation with MAE / RMSE / R² metrics
- save / load via joblib
- Incremental re-training support
"""

from __future__ import annotations

import os
import logging
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

logger = logging.getLogger(__name__)

CACHE_DIR = Path(__file__).parent / "cache"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
MODEL_PATH = CACHE_DIR / "traffic_forecaster.joblib"
SCALER_PATH = CACHE_DIR / "traffic_scaler.joblib"

# Weather encoding
WEATHER_MAP = {"sunny": 0, "cloudy": 1, "rainy": 2, "foggy": 3, "snow": 4}

# Peak-hour congestion profiles (hour-of-day -> base congestion)
HOUR_CONGESTION_PROFILE = {
    0: 5, 1: 3, 2: 2, 3: 2, 4: 4, 5: 10,
    6: 25, 7: 65, 8: 80, 9: 70, 10: 45, 11: 50,
    12: 60, 13: 55, 14: 45, 15: 50, 16: 65, 17: 85,
    18: 75, 19: 55, 20: 40, 21: 30, 22: 20, 23: 12,
}


@dataclass
class TrafficMetrics:
    """Container for model evaluation metrics."""
    mae: float
    rmse: float
    r2: float
    cv_mae_mean: float
    cv_mae_std: float
    train_samples: int
    test_samples: int

    def to_dict(self) -> Dict:
        return {
            "mae": round(self.mae, 4),
            "rmse": round(self.rmse, 4),
            "r2": round(self.r2, 4),
            "cv_mae_mean": round(self.cv_mae_mean, 4),
            "cv_mae_std": round(self.cv_mae_std, 4),
            "train_samples": self.train_samples,
            "test_samples": self.test_samples,
        }


class TrafficForecaster:
    """
    Traffic congestion forecaster using Random Forest regression.

    Trains on historical traffic data enriched with temporal features
    (hour, day-of-week, is-weekend, month) and weather conditions to
    predict a congestion score in the range [0, 100].

    Usage::

        forecaster = TrafficForecaster()
        forecaster.train()                       # trains on synthetic data
        score = forecaster.predict_single(8, 1, 0)  # 8 AM, Monday, sunny
        print(score)  # e.g. 74.3
    """

    VERSION = "1.0.0"

    def __init__(
        self,
        n_estimators: int = 200,
        max_depth: int = 12,
        random_state: int = 42,
    ):
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.random_state = random_state
        self._model: Optional[RandomForestRegressor] = None
        self._scaler: Optional[StandardScaler] = None
        self._metrics: Optional[TrafficMetrics] = None
        self._feature_names: List[str] = []
        self._is_trained = False

    # ------------------------------------------------------------------
    # Feature engineering
    # ------------------------------------------------------------------

    @staticmethod
    def extract_features(
        hour: int,
        day_of_week: int,
        month: int,
        weather_code: int,
        is_holiday: int = 0,
    ) -> np.ndarray:
        """
        Extract a fixed feature vector from raw inputs.

        Parameters
        ----------
        hour : int, 0-23
        day_of_week : int, 0=Monday … 6=Sunday
        month : int, 1-12
        weather_code : int, see WEATHER_MAP
        is_holiday : int, 0 or 1

        Returns
        -------
        np.ndarray, shape (1, n_features)
        """
        is_weekend = int(day_of_week >= 5)
        is_morning_peak = int(7 <= hour <= 9)
        is_evening_peak = int(16 <= hour <= 19)
        is_night = int(22 <= hour or hour <= 5)
        sin_hour = np.sin(2 * np.pi * hour / 24)
        cos_hour = np.cos(2 * np.pi * hour / 24)
        sin_dow = np.sin(2 * np.pi * day_of_week / 7)
        cos_dow = np.cos(2 * np.pi * day_of_week / 7)
        sin_month = np.sin(2 * np.pi * (month - 1) / 12)
        cos_month = np.cos(2 * np.pi * (month - 1) / 12)
        base_congestion = HOUR_CONGESTION_PROFILE.get(hour, 30)

        return np.array([[
            hour, day_of_week, month, weather_code,
            is_weekend, is_morning_peak, is_evening_peak, is_night,
            sin_hour, cos_hour, sin_dow, cos_dow, sin_month, cos_month,
            base_congestion, is_holiday,
        ]])

    @classmethod
    def _feature_names_list(cls) -> List[str]:
        return [
            "hour", "day_of_week", "month", "weather_code",
            "is_weekend", "is_morning_peak", "is_evening_peak", "is_night",
            "sin_hour", "cos_hour", "sin_dow", "cos_dow", "sin_month", "cos_month",
            "base_congestion", "is_holiday",
        ]

    # ------------------------------------------------------------------
    # Synthetic data generation
    # ------------------------------------------------------------------

    def generate_training_data(self, n_days: int = 120) -> Tuple[pd.DataFrame, pd.Series]:
        """
        Generate synthetic hourly traffic data for *n_days* days.

        The congestion target is a noisy version of the hourly profile
        modified by day-of-week, weather, and seasonal factors.

        Returns
        -------
        X : pd.DataFrame of features
        y : pd.Series of congestion scores (0-100)
        """
        rng = np.random.RandomState(self.random_state)
        rows = []
        start = datetime(2024, 1, 1)

        for day_offset in range(n_days):
            dt = start + timedelta(days=day_offset)
            weather_code = rng.choice([0, 1, 2, 3], p=[0.5, 0.25, 0.2, 0.05])
            is_holiday = int(rng.random() < 0.05)

            for hour in range(24):
                base = HOUR_CONGESTION_PROFILE[hour]
                # Weekend reduction
                dow = dt.weekday()
                if dow >= 5:
                    base *= 0.55
                # Holiday reduction
                if is_holiday:
                    base *= 0.40
                # Weather effect
                weather_multiplier = {0: 1.0, 1: 1.05, 2: 1.20, 3: 1.15, 4: 1.30}[weather_code]
                base *= weather_multiplier
                # Seasonal variation (summer hotter → more AC → more trips)
                month = dt.month
                seasonal = 1.0 + 0.10 * np.sin(2 * np.pi * (month - 1) / 12)
                base *= seasonal
                # Gaussian noise
                noise = rng.normal(0, 4)
                congestion = float(np.clip(base + noise, 0, 100))

                feat = self.extract_features(hour, dow, month, weather_code, is_holiday)
                rows.append(list(feat[0]) + [congestion])

        cols = self._feature_names_list() + ["congestion_score"]
        df = pd.DataFrame(rows, columns=cols)
        X = df[self._feature_names_list()]
        y = df["congestion_score"]
        return X, y

    # ------------------------------------------------------------------
    # Training
    # ------------------------------------------------------------------

    def train(self, X: Optional[pd.DataFrame] = None, y: Optional[pd.Series] = None) -> TrafficMetrics:
        """
        Train (or re-train) the Random Forest model.

        If X and y are not provided, synthetic data is auto-generated.

        Returns
        -------
        TrafficMetrics with evaluation results
        """
        if X is None or y is None:
            logger.info("No training data provided – generating synthetic dataset …")
            X, y = self.generate_training_data(n_days=120)

        logger.info(f"Training TrafficForecaster on {len(X)} samples …")

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.15, random_state=self.random_state
        )

        self._scaler = StandardScaler()
        X_train_sc = self._scaler.fit_transform(X_train.to_numpy())
        X_test_sc = self._scaler.transform(X_test.to_numpy())

        self._model = RandomForestRegressor(
            n_estimators=self.n_estimators,
            max_depth=self.max_depth,
            min_samples_leaf=2,
            n_jobs=-1,
            random_state=self.random_state,
        )
        self._model.fit(X_train_sc, y_train)

        # Cross-validation
        cv_scores = cross_val_score(
            self._model, self._scaler.transform(X.to_numpy()), y,
            scoring="neg_mean_absolute_error", cv=5, n_jobs=-1
        )
        cv_mae = -cv_scores

        # Evaluation on held-out test set
        y_pred = self._model.predict(X_test_sc)
        mae = mean_absolute_error(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)

        self._metrics = TrafficMetrics(
            mae=mae, rmse=rmse, r2=r2,
            cv_mae_mean=cv_mae.mean(),
            cv_mae_std=cv_mae.std(),
            train_samples=len(X_train),
            test_samples=len(X_test),
        )
        self._feature_names = list(X.columns)
        self._is_trained = True

        logger.info(
            f"Training complete – MAE={mae:.2f}, RMSE={rmse:.2f}, R²={r2:.3f}"
        )
        return self._metrics

    # ------------------------------------------------------------------
    # Inference
    # ------------------------------------------------------------------

    def predict_single(
        self,
        hour: int,
        day_of_week: int,
        weather_code: int,
        month: Optional[int] = None,
        is_holiday: int = 0,
    ) -> float:
        """Predict congestion score for a single time-point."""
        if not self._is_trained:
            raise RuntimeError("Model is not trained. Call train() first.")
        if month is None:
            month = datetime.now().month
        feat = self.extract_features(hour, day_of_week, month, weather_code, is_holiday)
        feat_sc = self._scaler.transform(feat)
        score = float(self._model.predict(feat_sc)[0])
        return round(np.clip(score, 0, 100), 2)

    def predict_batch(self, records: List[Dict]) -> List[float]:
        """
        Predict congestion for multiple records.

        Each record must have keys: hour, day_of_week, weather_code,
        and optionally: month, is_holiday.
        """
        if not self._is_trained:
            raise RuntimeError("Model is not trained. Call train() first.")
        rows = []
        for r in records:
            month = r.get("month", datetime.now().month)
            feat = self.extract_features(
                r["hour"], r["day_of_week"], month,
                r.get("weather_code", 0), r.get("is_holiday", 0)
            )
            rows.append(feat[0])
        X = np.array(rows)
        X_sc = self._scaler.transform(X)
        preds = self._model.predict(X_sc)
        return [round(float(np.clip(p, 0, 100)), 2) for p in preds]

    def forecast_next_n_hours(
        self,
        n_hours: int = 24,
        start_dt: Optional[datetime] = None,
        weather_condition: str = "sunny",
    ) -> List[Dict]:
        """
        Generate an N-hour ahead forecast starting from start_dt.

        Returns list of dicts with timestamp and congestion_score.
        """
        if start_dt is None:
            start_dt = datetime.now().replace(minute=0, second=0, microsecond=0)

        weather_code = WEATHER_MAP.get(weather_condition.lower(), 0)
        results = []
        for i in range(n_hours):
            dt = start_dt + timedelta(hours=i)
            score = self.predict_single(
                hour=dt.hour,
                day_of_week=dt.weekday(),
                weather_code=weather_code,
                month=dt.month,
            )
            level = (
                "critical" if score >= 80
                else "high" if score >= 60
                else "medium" if score >= 40
                else "low"
            )
            results.append({
                "timestamp": dt.isoformat(),
                "hour": dt.hour,
                "congestion_score": score,
                "congestion_level": level,
            })
        return results

    def feature_importances(self) -> Dict[str, float]:
        """Return feature importances dict (requires trained model)."""
        if not self._is_trained:
            return {}
        importances = self._model.feature_importances_
        return {
            name: round(float(imp), 6)
            for name, imp in sorted(
                zip(self._feature_names, importances),
                key=lambda x: -x[1],
            )
        }

    # ------------------------------------------------------------------
    # Persistence
    # ------------------------------------------------------------------

    def save(self, path: Optional[Path] = None) -> Path:
        """Serialise model and scaler to disk using joblib."""
        if not self._is_trained:
            raise RuntimeError("Cannot save untrained model.")
        save_path = Path(path) if path else MODEL_PATH
        payload = {
            "model": self._model,
            "scaler": self._scaler,
            "metrics": self._metrics,
            "feature_names": self._feature_names,
            "version": self.VERSION,
            "saved_at": datetime.utcnow().isoformat(),
        }
        joblib.dump(payload, save_path, compress=3)
        logger.info(f"TrafficForecaster saved to {save_path}")
        return save_path

    @classmethod
    def load(cls, path: Optional[Path] = None) -> "TrafficForecaster":
        """Load a previously saved model from disk."""
        load_path = Path(path) if path else MODEL_PATH
        if not load_path.exists():
            raise FileNotFoundError(f"Model file not found: {load_path}")
        payload = joblib.load(load_path)
        instance = cls()
        instance._model = payload["model"]
        instance._scaler = payload["scaler"]
        instance._metrics = payload.get("metrics")
        instance._feature_names = payload.get("feature_names", cls._feature_names_list())
        instance._is_trained = True
        logger.info(f"TrafficForecaster loaded from {load_path} (v{payload.get('version','?')})")
        return instance

    @classmethod
    def load_or_train(cls) -> "TrafficForecaster":
        """Load from cache if available, else train fresh and save."""
        if MODEL_PATH.exists():
            try:
                return cls.load()
            except Exception as exc:
                logger.warning(f"Failed to load cached model ({exc}), retraining …")
        instance = cls()
        instance.train()
        instance.save()
        return instance

    # ------------------------------------------------------------------
    # Repr
    # ------------------------------------------------------------------

    def __repr__(self) -> str:
        status = f"trained, MAE={self._metrics.mae:.2f}" if self._is_trained else "not trained"
        return f"TrafficForecaster(n_estimators={self.n_estimators}, {status})"
