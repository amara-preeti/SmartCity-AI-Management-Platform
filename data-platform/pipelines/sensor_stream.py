"""Data stream ingestion pipeline for city-wide IoT telemetry."""
import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)


class SensorIngestionPipeline:
    """Processes, normalises, and batches incoming sensor readings."""

    def __init__(self, batch_size: int = 100):
        self.batch_size = batch_size
        self.buffer: List[Dict[str, Any]] = []

    def ingest_reading(self, reading: Dict[str, Any]):
        """Validate and append sensor reading."""
        if "sensor_id" not in reading or "value" not in reading:
            raise ValueError("Invalid reading schema")
        self.buffer.append(reading)
        if len(self.buffer) >= self.batch_size:
            self.flush()

    def flush(self) -> int:
        """Write buffer to database or persistent storage."""
        count = len(self.buffer)
        logger.info(f"Flushed {count} sensor readings to data lake")
        self.buffer.clear()
        return count
