"""
Anomaly Detector for Water and Energy Consumption
===================================================
Uses IsolationForest for unsupervised anomaly detection on sensor readings.
Separate model instances are maintained for water and energy meters.

Features:
- Feature engineering with rolling statistics
- Anomaly scoring and severity thresholding
- Separate models per utility type
- Training pipeline with synthetic data
- Batch inference and single-point detection
"""

from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

logger = logging.getLogger(__name__)

CACHE_DIR = Path(__file__).parent / "cache"
CACHE_DIR.mkdir(parents=True, exist_ok=True)

WATER_MODEL_PATH = CACHE_DIR / "anomaly_water.joblib"
ENERGY_MODEL_PATH = CACHE_DIR / "anomaly_energy.joblib"


# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------

@dataclass
class AnomalyResult:
    """Result for a single reading anomaly check."""
    index: int
    timestamp: Optional[str]
    value: float
    anomaly_score: float
    is_anomaly: bool
    severity: str  # normal | warning | critical

    def to_dict(self) -> Dict:
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "value": round(self.value, 4),
            "anomaly_score": round(self.anomaly_score, 6),
            "is_anomaly": self.is_anomaly,
            "severity": self.severity,
        }


# ---------------------------------------------------------------------------
# Anomaly Detector
# ---------------------------------------------------------------------------

class AnomalyDetector:
    """
    Isolation-Forest-based anomaly detector for utility meter readings.

    Supports both water and energy meters with dedicated model instances.
    Applies rolling-window feature engineering before scoring.

    Usage::

        detector = AnomalyDetector(meter_type="water")
        detector.train()
        results = detector.detect([120, 115, 450, 112, 118])  # 450 is anomalous
    """

    VERSION = "1.0.0"

    # Contamination: expected fraction of anomalies in training data
    CONTAMINATION = {
        "water": 0.05,
        "energy": 0.05,
    }

    # Typical daily profiles (hour -> multiplier relative to mean)
    ENERGY_HOURLY_PROFILE = {
        0: 0.50, 1: 0.45, 2: 0.42, 3: 0.40, 4: 0.42, 5: 0.55,
        6: 0.80, 7: 1.10, 8: 1.25, 9: 1.20, 10: 1.15, 11: 1.10,
        12: 1.20, 13: 1.15, 14: 1.10, 15: 1.05, 16: 1.15, 17: 1.30,
        18: 1.35, 19: 1.25, 20: 1.10, 21: 0.90, 22: 0.70, 23: 0.58,
    }

    WATER_HOURLY_PROFILE = {
        0: 0.30, 1: 0.25, 2: 0.22, 3: 0.20, 4: 0.25, 5: 0.50,
        6: 0.90, 7: 1.20, 8: 1.10, 9: 0.85, 10: 0.80, 11: 0.85,
        12: 1.00, 13: 0.90, 14: 0.80, 15: 0.78, 16: 0.85, 17: 1.10,
        18: 1.15, 19: 1.05, 20: 0.95, 21: 0.80, 22: 0.60, 23: 0.40,
    }

    def __init__(self, meter_type: str = "water", random_state: int = 42):
        if meter_type not in ("water", "energy"):
            raise ValueError("meter_type must be 'water' or 'energy'")
        self.meter_type = meter_type
        self.random_state = random_state
        self._model: Optional[IsolationForest] = None
        self._scaler: Optional[StandardScaler] = None
        self._is_trained = False
        self._threshold: float = -0.1  # default decision threshold

    # ------------------------------------------------------------------
    # Feature engineering
    # ------------------------------------------------------------------

    @staticmethod
    def _add_time_features(df: pd.DataFrame, dt_col: str = "timestamp") -> pd.DataFrame:
        """Add hour, dayofweek, is_weekend columns if timestamp available."""
        if dt_col in df.columns:
            df[dt_col] = pd.to_datetime(df[dt_col])
            df["hour"] = df[dt_col].dt.hour
            df["dayofweek"] = df[dt_col].dt.dayofweek
            df["is_weekend"] = (df["dayofweek"] >= 5).astype(int)
            df["month"] = df[dt_col].dt.month
        else:
            df["hour"] = 0
            df["dayofweek"] = 0
            df["is_weekend"] = 0
            df["month"] = 1
        return df

    @staticmethod
    def _add_rolling_features(series: pd.Series, windows: Optional[List[int]] = None) -> pd.DataFrame:
        """Add rolling mean and std for given window sizes."""
        if windows is None:
            windows = [3, 6, 24]
        df = pd.DataFrame({"value": series})
        for w in windows:
            df[f"rolling_mean_{w}"] = series.rolling(w, min_periods=1).mean()
            df[f"rolling_std_{w}"] = series.rolling(w, min_periods=1).std().fillna(0)
        df["diff_1"] = series.diff(1).fillna(0)
        df["diff_2"] = series.diff(2).fillna(0)
        df["pct_change"] = series.pct_change().fillna(0).clip(-5, 5)
        return df

    def _build_feature_matrix(
        self,
        readings: List[float],
        timestamps: Optional[List[str]] = None,
    ) -> np.ndarray:
        """Combine value readings with time and rolling features."""
        if timestamps is not None and len(timestamps) != len(readings):
            raise ValueError(
                f"timestamps length ({len(timestamps)}) must match readings length ({len(readings)})"
            )
        series = pd.Series(readings, dtype=float)
        feat_df = self._add_rolling_features(series)

        if timestamps:
            ts_df = pd.DataFrame({"timestamp": timestamps})
            ts_df = self._add_time_features(ts_df)
            feat_df["hour"] = ts_df["hour"].values
            feat_df["dayofweek"] = ts_df["dayofweek"].values
            feat_df["is_weekend"] = ts_df["is_weekend"].values
            feat_df["month"] = ts_df["month"].values
        else:
            feat_df["hour"] = 0
            feat_df["dayofweek"] = 0
            feat_df["is_weekend"] = 0
            feat_df["month"] = 6

        return feat_df.values.astype(float)

    # ------------------------------------------------------------------
    # Synthetic data generation
    # ------------------------------------------------------------------

    def generate_training_data(
        self,
        n_days: int = 90,
        anomaly_fraction: float = 0.05,
    ) -> Tuple[List[float], List[str]]:
        """
        Generate synthetic hourly utility readings.

        Returns
        -------
        readings, timestamps
        """
        rng = np.random.RandomState(self.random_state)
        readings: List[float] = []
        timestamps: List[str] = []
        profile = (
            self.ENERGY_HOURLY_PROFILE if self.meter_type == "energy"
            else self.WATER_HOURLY_PROFILE
        )
        base_mean = 250.0 if self.meter_type == "energy" else 80.0
        base_noise_std = 15.0 if self.meter_type == "energy" else 8.0

        start = datetime(2024, 1, 1)
        for day in range(n_days):
            dt = start + timedelta(days=day)
            # Weekend factor
            weekend_factor = 0.75 if dt.weekday() >= 5 else 1.0
            for hour in range(24):
                ts = dt + timedelta(hours=hour)
                multiplier = profile[hour] * weekend_factor
                seasonal = 1.0 + 0.12 * np.sin(2 * np.pi * (dt.month - 1) / 12)
                value = base_mean * multiplier * seasonal + rng.normal(0, base_noise_std)
                # Inject anomalies
                if rng.random() < anomaly_fraction:
                    anomaly_type = rng.choice(["spike", "drop", "sustained"])
                    if anomaly_type == "spike":
                        value *= rng.uniform(3.0, 6.0)
                    elif anomaly_type == "drop":
                        value *= rng.uniform(0.05, 0.20)
                    else:
                        value *= rng.uniform(2.0, 3.5)
                readings.append(max(0.0, value))
                timestamps.append(ts.isoformat())

        return readings, timestamps

    # ------------------------------------------------------------------
    # Training
    # ------------------------------------------------------------------

    def train(
        self,
        readings: Optional[List[float]] = None,
        timestamps: Optional[List[str]] = None,
        n_days: int = 90,
    ) -> Dict:
        """
        Train the IsolationForest model.

        If readings are None, synthetic data is generated automatically.

        Returns training summary dict.
        """
        if readings is None:
            logger.info(f"Generating synthetic {self.meter_type} data for training …")
            readings, timestamps = self.generate_training_data(n_days=n_days)

        logger.info(f"Training AnomalyDetector ({self.meter_type}) on {len(readings)} samples …")

        X = self._build_feature_matrix(readings, timestamps)
        self._scaler = StandardScaler()
        X_sc = self._scaler.fit_transform(X)

        contamination = self.CONTAMINATION.get(self.meter_type, 0.05)
        self._model = IsolationForest(
            n_estimators=200,
            contamination=contamination,
            max_samples="auto",
            random_state=self.random_state,
            n_jobs=-1,
        )
        self._model.fit(X_sc)
        self._is_trained = True

        # Calibrate threshold on training data
        scores = self._model.score_samples(X_sc)
        self._threshold = float(np.percentile(scores, contamination * 100))

        n_anomalies = int((self._model.predict(X_sc) == -1).sum())
        logger.info(
            f"Training complete – {n_anomalies}/{len(readings)} anomalies detected in training set"
        )
        return {
            "meter_type": self.meter_type,
            "n_samples": len(readings),
            "n_anomalies_train": n_anomalies,
            "contamination": contamination,
            "threshold": round(self._threshold, 6),
        }

    # ------------------------------------------------------------------
    # Inference
    # ------------------------------------------------------------------

    def _score_severity(self, anomaly_score: float) -> str:
        """Map anomaly score to severity label."""
        if anomaly_score > -0.05:
            return "normal"
        if anomaly_score > -0.15:
            return "warning"
        return "critical"

    def detect(
        self,
        readings: List[float],
        timestamps: Optional[List[str]] = None,
    ) -> List[AnomalyResult]:
        """
        Detect anomalies in a sequence of readings.

        Returns list of AnomalyResult for each reading.
        """
        if not self._is_trained:
            raise RuntimeError("Model is not trained. Call train() first.")
        X = self._build_feature_matrix(readings, timestamps)
        X_sc = self._scaler.transform(X)
        scores = self._model.score_samples(X_sc)
        labels = self._model.predict(X_sc)  # 1=normal, -1=anomaly

        results: List[AnomalyResult] = []
        for i, (reading, score, label) in enumerate(zip(readings, scores, labels)):
            is_anomaly = bool(label == -1)
            ts = timestamps[i] if timestamps and i < len(timestamps) else None
            results.append(AnomalyResult(
                index=i,
                timestamp=ts,
                value=float(reading),
                anomaly_score=float(score),
                is_anomaly=is_anomaly,
                severity="normal" if not is_anomaly else self._score_severity(float(score)),
            ))
        return results

    def detect_summary(
        self,
        readings: List[float],
        timestamps: Optional[List[str]] = None,
    ) -> Dict:
        """Convenience method that returns a summary dict with anomaly list."""
        results = self.detect(readings, timestamps)
        anomalies = [r.to_dict() for r in results if r.is_anomaly]
        return {
            "meter_type": self.meter_type,
            "total_readings": len(readings),
            "anomaly_count": len(anomalies),
            "anomaly_rate": round(len(anomalies) / max(len(readings), 1), 4),
            "anomalies": anomalies,
        }

    # ------------------------------------------------------------------
    # Persistence
    # ------------------------------------------------------------------

    def save(self, path: Optional[Path] = None) -> Path:
        """Persist model and scaler to disk."""
        if not self._is_trained:
            raise RuntimeError("Cannot save untrained model.")
        default_path = WATER_MODEL_PATH if self.meter_type == "water" else ENERGY_MODEL_PATH
        save_path = Path(path) if path else default_path
        payload = {
            "model": self._model,
            "scaler": self._scaler,
            "threshold": self._threshold,
            "meter_type": self.meter_type,
            "version": self.VERSION,
            "saved_at": datetime.utcnow().isoformat(),
        }
        joblib.dump(payload, save_path, compress=3)
        logger.info(f"AnomalyDetector ({self.meter_type}) saved to {save_path}")
        return save_path

    @classmethod
    def load(cls, meter_type: str, path: Optional[Path] = None) -> "AnomalyDetector":
        """Load a saved model from disk."""
        default_path = WATER_MODEL_PATH if meter_type == "water" else ENERGY_MODEL_PATH
        load_path = Path(path) if path else default_path
        if not load_path.exists():
            raise FileNotFoundError(f"Model file not found: {load_path}")
        payload = joblib.load(load_path)
        instance = cls(meter_type=meter_type)
        instance._model = payload["model"]
        instance._scaler = payload["scaler"]
        instance._threshold = payload.get("threshold", -0.1)
        instance._is_trained = True
        logger.info(f"AnomalyDetector ({meter_type}) loaded from {load_path}")
        return instance

    @classmethod
    def load_or_train(cls, meter_type: str) -> "AnomalyDetector":
        """Load from cache if available, else train and save."""
        default_path = WATER_MODEL_PATH if meter_type == "water" else ENERGY_MODEL_PATH
        if default_path.exists():
            try:
                return cls.load(meter_type)
            except Exception as exc:
                logger.warning(f"Failed to load cached {meter_type} model ({exc}), retraining …")
        instance = cls(meter_type=meter_type)
        instance.train()
        instance.save()
        return instance

    def __repr__(self) -> str:
        status = "trained" if self._is_trained else "not trained"
        return f"AnomalyDetector(meter_type={self.meter_type!r}, {status})"
