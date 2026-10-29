"""Sample data generator for testing and demos."""
from __future__ import annotations

import random
from datetime import datetime, timedelta
from typing import Dict, List


class SampleDataProvider:
    """Generates synthetic sensor data and bin coordinates for AI service demos."""

    def get_sample_readings(self, meter_type: str, n: int = 50) -> List[float]:
        """Generate realistic water or energy meter readings."""
        readings = []
        base = 25.0 if meter_type == "water" else 150.0
        scale = 5.0 if meter_type == "water" else 20.0

        for i in range(n):
            val = max(0.5, round(random.gauss(base, scale), 2))
            # Inject occasional anomalies
            if i in (12, 33, 44):
                val = round(val * random.choice([2.5, 3.2]), 2)
            readings.append(val)
        return readings

    def get_sample_bins(self, n: int = 20) -> List[Dict]:
        """Generate sample waste bin items with coordinates and fill levels."""
        base_lat, base_lon = 17.3850, 78.4867
        bins = []
        for i in range(1, n + 1):
            bins.append({
                "bin_id": f"BIN-{i:03d}",
                "latitude": round(base_lat + random.uniform(-0.04, 0.04), 6),
                "longitude": round(base_lon + random.uniform(-0.04, 0.04), 6),
                "fill_level_pct": round(random.uniform(20.0, 98.0), 1),
                "bin_type": random.choice(["general", "recyclable", "organic", "hazardous"]),
            })
        return bins
