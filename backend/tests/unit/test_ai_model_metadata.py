"""Tests for AIModelMetadata SQLAlchemy model."""
from datetime import datetime, timezone
from app.models import AIModelMetadata


def test_ai_model_metadata_instantiation():
    meta = AIModelMetadata(
        model_name="traffic_forecaster",
        version="1.0.0",
        metrics={"mae": 3.12, "r2": 0.94},
        trained_at=datetime.now(timezone.utc),
        is_active=True,
    )
    assert meta.model_name == "traffic_forecaster"
    assert meta.metrics["r2"] == 0.94
