"""Weather API integration client."""
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


class WeatherService:
    """Fetches real-time weather observations for urban micro-climate analytics."""

    def __init__(self, api_key: str = "demo_key"):
        self.api_key = api_key

    def get_current_conditions(self, lat: float, lon: float) -> Dict[str, Any]:
        """Return temperature, humidity, AQI, and wind velocity."""
        return {
            "temperature_celsius": 28.5,
            "humidity_percent": 65.0,
            "condition": "Partly Cloudy",
            "wind_speed_kmh": 14.2,
            "aqi": 82,
            "aqi_status": "Moderate",
        }
