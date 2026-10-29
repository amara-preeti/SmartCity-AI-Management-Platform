"""Pydantic Validation Models for Electric Bus Pantograph Charger Telemetry."""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class ElectricBusPantographChargerTelemetryBaseModel(BaseModel):
    domain_id: str = '078'
    station_name: str = Field(..., min_length=2)
    ward_id: int = Field(..., ge=1, le=100)
    operational_rating: float = Field(100.0, ge=0.0, le=100.0)

class ElectricBusPantographChargerTelemetrySummaryResponse(BaseModel):
    domain_id: str
    domain_title: str
    category: str
    total_nodes: int
    overall_health: float
    anomalies_detected: int
    last_evaluation: str

class ElectricBusPantographChargerTelemetryTelemetrySchema01(BaseModel):
    """Validation schema 1 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(1, ge=1)
    sensor_code: str = 'SENS-078-001'
    reading_primary: float = Field(3.14, ge=0.0)
    reading_secondary: float = Field(1.62, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter01(BaseModel):
    """Filter configuration schema 1."""
    filter_id: str = 'FILT-078-1'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema02(BaseModel):
    """Validation schema 2 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(2, ge=1)
    sensor_code: str = 'SENS-078-002'
    reading_primary: float = Field(6.28, ge=0.0)
    reading_secondary: float = Field(3.24, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter02(BaseModel):
    """Filter configuration schema 2."""
    filter_id: str = 'FILT-078-2'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema03(BaseModel):
    """Validation schema 3 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(3, ge=1)
    sensor_code: str = 'SENS-078-003'
    reading_primary: float = Field(9.42, ge=0.0)
    reading_secondary: float = Field(4.85, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter03(BaseModel):
    """Filter configuration schema 3."""
    filter_id: str = 'FILT-078-3'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema04(BaseModel):
    """Validation schema 4 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(4, ge=1)
    sensor_code: str = 'SENS-078-004'
    reading_primary: float = Field(12.56, ge=0.0)
    reading_secondary: float = Field(6.47, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter04(BaseModel):
    """Filter configuration schema 4."""
    filter_id: str = 'FILT-078-4'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema05(BaseModel):
    """Validation schema 5 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(5, ge=1)
    sensor_code: str = 'SENS-078-005'
    reading_primary: float = Field(15.70, ge=0.0)
    reading_secondary: float = Field(8.09, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter05(BaseModel):
    """Filter configuration schema 5."""
    filter_id: str = 'FILT-078-5'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema06(BaseModel):
    """Validation schema 6 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(6, ge=1)
    sensor_code: str = 'SENS-078-006'
    reading_primary: float = Field(18.84, ge=0.0)
    reading_secondary: float = Field(9.71, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter06(BaseModel):
    """Filter configuration schema 6."""
    filter_id: str = 'FILT-078-6'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema07(BaseModel):
    """Validation schema 7 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(7, ge=1)
    sensor_code: str = 'SENS-078-007'
    reading_primary: float = Field(21.98, ge=0.0)
    reading_secondary: float = Field(11.33, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter07(BaseModel):
    """Filter configuration schema 7."""
    filter_id: str = 'FILT-078-7'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema08(BaseModel):
    """Validation schema 8 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(8, ge=1)
    sensor_code: str = 'SENS-078-008'
    reading_primary: float = Field(25.12, ge=0.0)
    reading_secondary: float = Field(12.94, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter08(BaseModel):
    """Filter configuration schema 8."""
    filter_id: str = 'FILT-078-8'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema09(BaseModel):
    """Validation schema 9 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(9, ge=1)
    sensor_code: str = 'SENS-078-009'
    reading_primary: float = Field(28.26, ge=0.0)
    reading_secondary: float = Field(14.56, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter09(BaseModel):
    """Filter configuration schema 9."""
    filter_id: str = 'FILT-078-9'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema10(BaseModel):
    """Validation schema 10 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(10, ge=1)
    sensor_code: str = 'SENS-078-010'
    reading_primary: float = Field(31.40, ge=0.0)
    reading_secondary: float = Field(16.18, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter10(BaseModel):
    """Filter configuration schema 10."""
    filter_id: str = 'FILT-078-10'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema11(BaseModel):
    """Validation schema 11 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(11, ge=1)
    sensor_code: str = 'SENS-078-011'
    reading_primary: float = Field(34.54, ge=0.0)
    reading_secondary: float = Field(17.80, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter11(BaseModel):
    """Filter configuration schema 11."""
    filter_id: str = 'FILT-078-11'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema12(BaseModel):
    """Validation schema 12 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(12, ge=1)
    sensor_code: str = 'SENS-078-012'
    reading_primary: float = Field(37.68, ge=0.0)
    reading_secondary: float = Field(19.42, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter12(BaseModel):
    """Filter configuration schema 12."""
    filter_id: str = 'FILT-078-12'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema13(BaseModel):
    """Validation schema 13 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(13, ge=1)
    sensor_code: str = 'SENS-078-013'
    reading_primary: float = Field(40.82, ge=0.0)
    reading_secondary: float = Field(21.03, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter13(BaseModel):
    """Filter configuration schema 13."""
    filter_id: str = 'FILT-078-13'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema14(BaseModel):
    """Validation schema 14 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(14, ge=1)
    sensor_code: str = 'SENS-078-014'
    reading_primary: float = Field(43.96, ge=0.0)
    reading_secondary: float = Field(22.65, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter14(BaseModel):
    """Filter configuration schema 14."""
    filter_id: str = 'FILT-078-14'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema15(BaseModel):
    """Validation schema 15 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(15, ge=1)
    sensor_code: str = 'SENS-078-015'
    reading_primary: float = Field(47.10, ge=0.0)
    reading_secondary: float = Field(24.27, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter15(BaseModel):
    """Filter configuration schema 15."""
    filter_id: str = 'FILT-078-15'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema16(BaseModel):
    """Validation schema 16 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(16, ge=1)
    sensor_code: str = 'SENS-078-016'
    reading_primary: float = Field(50.24, ge=0.0)
    reading_secondary: float = Field(25.89, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter16(BaseModel):
    """Filter configuration schema 16."""
    filter_id: str = 'FILT-078-16'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema17(BaseModel):
    """Validation schema 17 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(17, ge=1)
    sensor_code: str = 'SENS-078-017'
    reading_primary: float = Field(53.38, ge=0.0)
    reading_secondary: float = Field(27.51, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter17(BaseModel):
    """Filter configuration schema 17."""
    filter_id: str = 'FILT-078-17'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema18(BaseModel):
    """Validation schema 18 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(18, ge=1)
    sensor_code: str = 'SENS-078-018'
    reading_primary: float = Field(56.52, ge=0.0)
    reading_secondary: float = Field(29.12, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter18(BaseModel):
    """Filter configuration schema 18."""
    filter_id: str = 'FILT-078-18'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema19(BaseModel):
    """Validation schema 19 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(19, ge=1)
    sensor_code: str = 'SENS-078-019'
    reading_primary: float = Field(59.66, ge=0.0)
    reading_secondary: float = Field(30.74, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter19(BaseModel):
    """Filter configuration schema 19."""
    filter_id: str = 'FILT-078-19'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema20(BaseModel):
    """Validation schema 20 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(20, ge=1)
    sensor_code: str = 'SENS-078-020'
    reading_primary: float = Field(62.80, ge=0.0)
    reading_secondary: float = Field(32.36, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter20(BaseModel):
    """Filter configuration schema 20."""
    filter_id: str = 'FILT-078-20'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema21(BaseModel):
    """Validation schema 21 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(21, ge=1)
    sensor_code: str = 'SENS-078-021'
    reading_primary: float = Field(65.94, ge=0.0)
    reading_secondary: float = Field(33.98, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter21(BaseModel):
    """Filter configuration schema 21."""
    filter_id: str = 'FILT-078-21'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema22(BaseModel):
    """Validation schema 22 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(22, ge=1)
    sensor_code: str = 'SENS-078-022'
    reading_primary: float = Field(69.08, ge=0.0)
    reading_secondary: float = Field(35.60, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter22(BaseModel):
    """Filter configuration schema 22."""
    filter_id: str = 'FILT-078-22'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema23(BaseModel):
    """Validation schema 23 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(23, ge=1)
    sensor_code: str = 'SENS-078-023'
    reading_primary: float = Field(72.22, ge=0.0)
    reading_secondary: float = Field(37.21, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter23(BaseModel):
    """Filter configuration schema 23."""
    filter_id: str = 'FILT-078-23'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema24(BaseModel):
    """Validation schema 24 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(24, ge=1)
    sensor_code: str = 'SENS-078-024'
    reading_primary: float = Field(75.36, ge=0.0)
    reading_secondary: float = Field(38.83, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter24(BaseModel):
    """Filter configuration schema 24."""
    filter_id: str = 'FILT-078-24'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema25(BaseModel):
    """Validation schema 25 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(25, ge=1)
    sensor_code: str = 'SENS-078-025'
    reading_primary: float = Field(78.50, ge=0.0)
    reading_secondary: float = Field(40.45, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter25(BaseModel):
    """Filter configuration schema 25."""
    filter_id: str = 'FILT-078-25'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema26(BaseModel):
    """Validation schema 26 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(26, ge=1)
    sensor_code: str = 'SENS-078-026'
    reading_primary: float = Field(81.64, ge=0.0)
    reading_secondary: float = Field(42.07, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter26(BaseModel):
    """Filter configuration schema 26."""
    filter_id: str = 'FILT-078-26'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema27(BaseModel):
    """Validation schema 27 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(27, ge=1)
    sensor_code: str = 'SENS-078-027'
    reading_primary: float = Field(84.78, ge=0.0)
    reading_secondary: float = Field(43.69, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter27(BaseModel):
    """Filter configuration schema 27."""
    filter_id: str = 'FILT-078-27'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema28(BaseModel):
    """Validation schema 28 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(28, ge=1)
    sensor_code: str = 'SENS-078-028'
    reading_primary: float = Field(87.92, ge=0.0)
    reading_secondary: float = Field(45.30, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter28(BaseModel):
    """Filter configuration schema 28."""
    filter_id: str = 'FILT-078-28'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema29(BaseModel):
    """Validation schema 29 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(29, ge=1)
    sensor_code: str = 'SENS-078-029'
    reading_primary: float = Field(91.06, ge=0.0)
    reading_secondary: float = Field(46.92, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter29(BaseModel):
    """Filter configuration schema 29."""
    filter_id: str = 'FILT-078-29'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema30(BaseModel):
    """Validation schema 30 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(30, ge=1)
    sensor_code: str = 'SENS-078-030'
    reading_primary: float = Field(94.20, ge=0.0)
    reading_secondary: float = Field(48.54, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter30(BaseModel):
    """Filter configuration schema 30."""
    filter_id: str = 'FILT-078-30'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema31(BaseModel):
    """Validation schema 31 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(31, ge=1)
    sensor_code: str = 'SENS-078-031'
    reading_primary: float = Field(97.34, ge=0.0)
    reading_secondary: float = Field(50.16, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter31(BaseModel):
    """Filter configuration schema 31."""
    filter_id: str = 'FILT-078-31'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema32(BaseModel):
    """Validation schema 32 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(32, ge=1)
    sensor_code: str = 'SENS-078-032'
    reading_primary: float = Field(100.48, ge=0.0)
    reading_secondary: float = Field(51.78, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter32(BaseModel):
    """Filter configuration schema 32."""
    filter_id: str = 'FILT-078-32'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema33(BaseModel):
    """Validation schema 33 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(33, ge=1)
    sensor_code: str = 'SENS-078-033'
    reading_primary: float = Field(103.62, ge=0.0)
    reading_secondary: float = Field(53.39, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter33(BaseModel):
    """Filter configuration schema 33."""
    filter_id: str = 'FILT-078-33'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema34(BaseModel):
    """Validation schema 34 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(34, ge=1)
    sensor_code: str = 'SENS-078-034'
    reading_primary: float = Field(106.76, ge=0.0)
    reading_secondary: float = Field(55.01, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter34(BaseModel):
    """Filter configuration schema 34."""
    filter_id: str = 'FILT-078-34'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema35(BaseModel):
    """Validation schema 35 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(35, ge=1)
    sensor_code: str = 'SENS-078-035'
    reading_primary: float = Field(109.90, ge=0.0)
    reading_secondary: float = Field(56.63, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter35(BaseModel):
    """Filter configuration schema 35."""
    filter_id: str = 'FILT-078-35'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema36(BaseModel):
    """Validation schema 36 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(36, ge=1)
    sensor_code: str = 'SENS-078-036'
    reading_primary: float = Field(113.04, ge=0.0)
    reading_secondary: float = Field(58.25, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter36(BaseModel):
    """Filter configuration schema 36."""
    filter_id: str = 'FILT-078-36'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema37(BaseModel):
    """Validation schema 37 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(37, ge=1)
    sensor_code: str = 'SENS-078-037'
    reading_primary: float = Field(116.18, ge=0.0)
    reading_secondary: float = Field(59.87, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter37(BaseModel):
    """Filter configuration schema 37."""
    filter_id: str = 'FILT-078-37'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema38(BaseModel):
    """Validation schema 38 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(38, ge=1)
    sensor_code: str = 'SENS-078-038'
    reading_primary: float = Field(119.32, ge=0.0)
    reading_secondary: float = Field(61.48, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter38(BaseModel):
    """Filter configuration schema 38."""
    filter_id: str = 'FILT-078-38'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema39(BaseModel):
    """Validation schema 39 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(39, ge=1)
    sensor_code: str = 'SENS-078-039'
    reading_primary: float = Field(122.46, ge=0.0)
    reading_secondary: float = Field(63.10, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter39(BaseModel):
    """Filter configuration schema 39."""
    filter_id: str = 'FILT-078-39'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class ElectricBusPantographChargerTelemetryTelemetrySchema40(BaseModel):
    """Validation schema 40 for Electric Bus Pantograph Charger Telemetry."""
    sequence_id: int = Field(40, ge=1)
    sensor_code: str = 'SENS-078-040'
    reading_primary: float = Field(125.60, ge=0.0)
    reading_secondary: float = Field(64.72, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class ElectricBusPantographChargerTelemetryAggregateFilter40(BaseModel):
    """Filter configuration schema 40."""
    filter_id: str = 'FILT-078-40'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True
