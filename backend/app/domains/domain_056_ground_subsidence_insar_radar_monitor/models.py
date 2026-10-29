"""Pydantic Validation Models for Ground Subsidence InSAR Radar Monitor."""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class GroundSubsidenceInsarRadarMonitorBaseModel(BaseModel):
    domain_id: str = '056'
    station_name: str = Field(..., min_length=2)
    ward_id: int = Field(..., ge=1, le=100)
    operational_rating: float = Field(100.0, ge=0.0, le=100.0)

class GroundSubsidenceInsarRadarMonitorSummaryResponse(BaseModel):
    domain_id: str
    domain_title: str
    category: str
    total_nodes: int
    overall_health: float
    anomalies_detected: int
    last_evaluation: str

class GroundSubsidenceInsarRadarMonitorTelemetrySchema01(BaseModel):
    """Validation schema 1 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(1, ge=1)
    sensor_code: str = 'SENS-056-001'
    reading_primary: float = Field(3.14, ge=0.0)
    reading_secondary: float = Field(1.62, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter01(BaseModel):
    """Filter configuration schema 1."""
    filter_id: str = 'FILT-056-1'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema02(BaseModel):
    """Validation schema 2 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(2, ge=1)
    sensor_code: str = 'SENS-056-002'
    reading_primary: float = Field(6.28, ge=0.0)
    reading_secondary: float = Field(3.24, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter02(BaseModel):
    """Filter configuration schema 2."""
    filter_id: str = 'FILT-056-2'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema03(BaseModel):
    """Validation schema 3 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(3, ge=1)
    sensor_code: str = 'SENS-056-003'
    reading_primary: float = Field(9.42, ge=0.0)
    reading_secondary: float = Field(4.85, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter03(BaseModel):
    """Filter configuration schema 3."""
    filter_id: str = 'FILT-056-3'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema04(BaseModel):
    """Validation schema 4 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(4, ge=1)
    sensor_code: str = 'SENS-056-004'
    reading_primary: float = Field(12.56, ge=0.0)
    reading_secondary: float = Field(6.47, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter04(BaseModel):
    """Filter configuration schema 4."""
    filter_id: str = 'FILT-056-4'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema05(BaseModel):
    """Validation schema 5 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(5, ge=1)
    sensor_code: str = 'SENS-056-005'
    reading_primary: float = Field(15.70, ge=0.0)
    reading_secondary: float = Field(8.09, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter05(BaseModel):
    """Filter configuration schema 5."""
    filter_id: str = 'FILT-056-5'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema06(BaseModel):
    """Validation schema 6 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(6, ge=1)
    sensor_code: str = 'SENS-056-006'
    reading_primary: float = Field(18.84, ge=0.0)
    reading_secondary: float = Field(9.71, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter06(BaseModel):
    """Filter configuration schema 6."""
    filter_id: str = 'FILT-056-6'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema07(BaseModel):
    """Validation schema 7 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(7, ge=1)
    sensor_code: str = 'SENS-056-007'
    reading_primary: float = Field(21.98, ge=0.0)
    reading_secondary: float = Field(11.33, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter07(BaseModel):
    """Filter configuration schema 7."""
    filter_id: str = 'FILT-056-7'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema08(BaseModel):
    """Validation schema 8 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(8, ge=1)
    sensor_code: str = 'SENS-056-008'
    reading_primary: float = Field(25.12, ge=0.0)
    reading_secondary: float = Field(12.94, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter08(BaseModel):
    """Filter configuration schema 8."""
    filter_id: str = 'FILT-056-8'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema09(BaseModel):
    """Validation schema 9 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(9, ge=1)
    sensor_code: str = 'SENS-056-009'
    reading_primary: float = Field(28.26, ge=0.0)
    reading_secondary: float = Field(14.56, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter09(BaseModel):
    """Filter configuration schema 9."""
    filter_id: str = 'FILT-056-9'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema10(BaseModel):
    """Validation schema 10 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(10, ge=1)
    sensor_code: str = 'SENS-056-010'
    reading_primary: float = Field(31.40, ge=0.0)
    reading_secondary: float = Field(16.18, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter10(BaseModel):
    """Filter configuration schema 10."""
    filter_id: str = 'FILT-056-10'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema11(BaseModel):
    """Validation schema 11 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(11, ge=1)
    sensor_code: str = 'SENS-056-011'
    reading_primary: float = Field(34.54, ge=0.0)
    reading_secondary: float = Field(17.80, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter11(BaseModel):
    """Filter configuration schema 11."""
    filter_id: str = 'FILT-056-11'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema12(BaseModel):
    """Validation schema 12 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(12, ge=1)
    sensor_code: str = 'SENS-056-012'
    reading_primary: float = Field(37.68, ge=0.0)
    reading_secondary: float = Field(19.42, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter12(BaseModel):
    """Filter configuration schema 12."""
    filter_id: str = 'FILT-056-12'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema13(BaseModel):
    """Validation schema 13 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(13, ge=1)
    sensor_code: str = 'SENS-056-013'
    reading_primary: float = Field(40.82, ge=0.0)
    reading_secondary: float = Field(21.03, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter13(BaseModel):
    """Filter configuration schema 13."""
    filter_id: str = 'FILT-056-13'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema14(BaseModel):
    """Validation schema 14 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(14, ge=1)
    sensor_code: str = 'SENS-056-014'
    reading_primary: float = Field(43.96, ge=0.0)
    reading_secondary: float = Field(22.65, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter14(BaseModel):
    """Filter configuration schema 14."""
    filter_id: str = 'FILT-056-14'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema15(BaseModel):
    """Validation schema 15 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(15, ge=1)
    sensor_code: str = 'SENS-056-015'
    reading_primary: float = Field(47.10, ge=0.0)
    reading_secondary: float = Field(24.27, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter15(BaseModel):
    """Filter configuration schema 15."""
    filter_id: str = 'FILT-056-15'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema16(BaseModel):
    """Validation schema 16 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(16, ge=1)
    sensor_code: str = 'SENS-056-016'
    reading_primary: float = Field(50.24, ge=0.0)
    reading_secondary: float = Field(25.89, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter16(BaseModel):
    """Filter configuration schema 16."""
    filter_id: str = 'FILT-056-16'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema17(BaseModel):
    """Validation schema 17 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(17, ge=1)
    sensor_code: str = 'SENS-056-017'
    reading_primary: float = Field(53.38, ge=0.0)
    reading_secondary: float = Field(27.51, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter17(BaseModel):
    """Filter configuration schema 17."""
    filter_id: str = 'FILT-056-17'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema18(BaseModel):
    """Validation schema 18 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(18, ge=1)
    sensor_code: str = 'SENS-056-018'
    reading_primary: float = Field(56.52, ge=0.0)
    reading_secondary: float = Field(29.12, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter18(BaseModel):
    """Filter configuration schema 18."""
    filter_id: str = 'FILT-056-18'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema19(BaseModel):
    """Validation schema 19 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(19, ge=1)
    sensor_code: str = 'SENS-056-019'
    reading_primary: float = Field(59.66, ge=0.0)
    reading_secondary: float = Field(30.74, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter19(BaseModel):
    """Filter configuration schema 19."""
    filter_id: str = 'FILT-056-19'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema20(BaseModel):
    """Validation schema 20 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(20, ge=1)
    sensor_code: str = 'SENS-056-020'
    reading_primary: float = Field(62.80, ge=0.0)
    reading_secondary: float = Field(32.36, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter20(BaseModel):
    """Filter configuration schema 20."""
    filter_id: str = 'FILT-056-20'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema21(BaseModel):
    """Validation schema 21 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(21, ge=1)
    sensor_code: str = 'SENS-056-021'
    reading_primary: float = Field(65.94, ge=0.0)
    reading_secondary: float = Field(33.98, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter21(BaseModel):
    """Filter configuration schema 21."""
    filter_id: str = 'FILT-056-21'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema22(BaseModel):
    """Validation schema 22 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(22, ge=1)
    sensor_code: str = 'SENS-056-022'
    reading_primary: float = Field(69.08, ge=0.0)
    reading_secondary: float = Field(35.60, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter22(BaseModel):
    """Filter configuration schema 22."""
    filter_id: str = 'FILT-056-22'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema23(BaseModel):
    """Validation schema 23 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(23, ge=1)
    sensor_code: str = 'SENS-056-023'
    reading_primary: float = Field(72.22, ge=0.0)
    reading_secondary: float = Field(37.21, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter23(BaseModel):
    """Filter configuration schema 23."""
    filter_id: str = 'FILT-056-23'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema24(BaseModel):
    """Validation schema 24 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(24, ge=1)
    sensor_code: str = 'SENS-056-024'
    reading_primary: float = Field(75.36, ge=0.0)
    reading_secondary: float = Field(38.83, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter24(BaseModel):
    """Filter configuration schema 24."""
    filter_id: str = 'FILT-056-24'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema25(BaseModel):
    """Validation schema 25 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(25, ge=1)
    sensor_code: str = 'SENS-056-025'
    reading_primary: float = Field(78.50, ge=0.0)
    reading_secondary: float = Field(40.45, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter25(BaseModel):
    """Filter configuration schema 25."""
    filter_id: str = 'FILT-056-25'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema26(BaseModel):
    """Validation schema 26 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(26, ge=1)
    sensor_code: str = 'SENS-056-026'
    reading_primary: float = Field(81.64, ge=0.0)
    reading_secondary: float = Field(42.07, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter26(BaseModel):
    """Filter configuration schema 26."""
    filter_id: str = 'FILT-056-26'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema27(BaseModel):
    """Validation schema 27 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(27, ge=1)
    sensor_code: str = 'SENS-056-027'
    reading_primary: float = Field(84.78, ge=0.0)
    reading_secondary: float = Field(43.69, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter27(BaseModel):
    """Filter configuration schema 27."""
    filter_id: str = 'FILT-056-27'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema28(BaseModel):
    """Validation schema 28 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(28, ge=1)
    sensor_code: str = 'SENS-056-028'
    reading_primary: float = Field(87.92, ge=0.0)
    reading_secondary: float = Field(45.30, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter28(BaseModel):
    """Filter configuration schema 28."""
    filter_id: str = 'FILT-056-28'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema29(BaseModel):
    """Validation schema 29 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(29, ge=1)
    sensor_code: str = 'SENS-056-029'
    reading_primary: float = Field(91.06, ge=0.0)
    reading_secondary: float = Field(46.92, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter29(BaseModel):
    """Filter configuration schema 29."""
    filter_id: str = 'FILT-056-29'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema30(BaseModel):
    """Validation schema 30 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(30, ge=1)
    sensor_code: str = 'SENS-056-030'
    reading_primary: float = Field(94.20, ge=0.0)
    reading_secondary: float = Field(48.54, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter30(BaseModel):
    """Filter configuration schema 30."""
    filter_id: str = 'FILT-056-30'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema31(BaseModel):
    """Validation schema 31 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(31, ge=1)
    sensor_code: str = 'SENS-056-031'
    reading_primary: float = Field(97.34, ge=0.0)
    reading_secondary: float = Field(50.16, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter31(BaseModel):
    """Filter configuration schema 31."""
    filter_id: str = 'FILT-056-31'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema32(BaseModel):
    """Validation schema 32 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(32, ge=1)
    sensor_code: str = 'SENS-056-032'
    reading_primary: float = Field(100.48, ge=0.0)
    reading_secondary: float = Field(51.78, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter32(BaseModel):
    """Filter configuration schema 32."""
    filter_id: str = 'FILT-056-32'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema33(BaseModel):
    """Validation schema 33 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(33, ge=1)
    sensor_code: str = 'SENS-056-033'
    reading_primary: float = Field(103.62, ge=0.0)
    reading_secondary: float = Field(53.39, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter33(BaseModel):
    """Filter configuration schema 33."""
    filter_id: str = 'FILT-056-33'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema34(BaseModel):
    """Validation schema 34 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(34, ge=1)
    sensor_code: str = 'SENS-056-034'
    reading_primary: float = Field(106.76, ge=0.0)
    reading_secondary: float = Field(55.01, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter34(BaseModel):
    """Filter configuration schema 34."""
    filter_id: str = 'FILT-056-34'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema35(BaseModel):
    """Validation schema 35 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(35, ge=1)
    sensor_code: str = 'SENS-056-035'
    reading_primary: float = Field(109.90, ge=0.0)
    reading_secondary: float = Field(56.63, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter35(BaseModel):
    """Filter configuration schema 35."""
    filter_id: str = 'FILT-056-35'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema36(BaseModel):
    """Validation schema 36 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(36, ge=1)
    sensor_code: str = 'SENS-056-036'
    reading_primary: float = Field(113.04, ge=0.0)
    reading_secondary: float = Field(58.25, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter36(BaseModel):
    """Filter configuration schema 36."""
    filter_id: str = 'FILT-056-36'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema37(BaseModel):
    """Validation schema 37 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(37, ge=1)
    sensor_code: str = 'SENS-056-037'
    reading_primary: float = Field(116.18, ge=0.0)
    reading_secondary: float = Field(59.87, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter37(BaseModel):
    """Filter configuration schema 37."""
    filter_id: str = 'FILT-056-37'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema38(BaseModel):
    """Validation schema 38 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(38, ge=1)
    sensor_code: str = 'SENS-056-038'
    reading_primary: float = Field(119.32, ge=0.0)
    reading_secondary: float = Field(61.48, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter38(BaseModel):
    """Filter configuration schema 38."""
    filter_id: str = 'FILT-056-38'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema39(BaseModel):
    """Validation schema 39 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(39, ge=1)
    sensor_code: str = 'SENS-056-039'
    reading_primary: float = Field(122.46, ge=0.0)
    reading_secondary: float = Field(63.10, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter39(BaseModel):
    """Filter configuration schema 39."""
    filter_id: str = 'FILT-056-39'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class GroundSubsidenceInsarRadarMonitorTelemetrySchema40(BaseModel):
    """Validation schema 40 for Ground Subsidence InSAR Radar Monitor."""
    sequence_id: int = Field(40, ge=1)
    sensor_code: str = 'SENS-056-040'
    reading_primary: float = Field(125.60, ge=0.0)
    reading_secondary: float = Field(64.72, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class GroundSubsidenceInsarRadarMonitorAggregateFilter40(BaseModel):
    """Filter configuration schema 40."""
    filter_id: str = 'FILT-056-40'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True
