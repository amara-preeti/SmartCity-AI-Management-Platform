"""IoT MQTT Client connector for sensor streaming."""
import logging
from typing import Callable, Optional

logger = logging.getLogger(__name__)


class IoTSensorSubscriber:
    """Subscribes to MQTT telemetry streams from IoT smart city sensors."""

    def __init__(self, broker_url: str = "localhost", port: int = 1883):
        self.broker_url = broker_url
        self.port = port
        self.is_connected = False

    def connect(self) -> bool:
        logger.info(f"Connecting to MQTT broker at {self.broker_url}:{self.port}...")
        self.is_connected = True
        return True

    def subscribe(self, topic: str, callback: Callable):
        if not self.is_connected:
            self.connect()
        logger.info(f"Subscribed to sensor topic: {topic}")
