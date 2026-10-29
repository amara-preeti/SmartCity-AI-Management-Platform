"""Pydantic Validation Models for City Soundscape Tranquility Acoustic Map."""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class CitySoundscapeTranquilityAcousticMapBaseModel(BaseModel):
    domain_id: str = '082'
    station_name: str = Field(..., min_length=2)
    ward_id: int = Field(..., ge=1, le=100)
    operational_rating: float = Field(100.0, ge=0.0, le=100.0)

class CitySoundscapeTranquilityAcousticMapSummaryResponse(BaseModel):
    domain_id: str
    domain_title: str
    category: str
    total_nodes: int
    overall_health: float
    anomalies_detected: int
    last_evaluation: str

class CitySoundscapeTranquilityAcousticMapTelemetrySchema01(BaseModel):
    """Validation schema 1 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(1, ge=1)
    sensor_code: str = 'SENS-082-001'
    reading_primary: float = Field(3.14, ge=0.0)
    reading_secondary: float = Field(1.62, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter01(BaseModel):
    """Filter configuration schema 1."""
    filter_id: str = 'FILT-082-1'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema02(BaseModel):
    """Validation schema 2 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(2, ge=1)
    sensor_code: str = 'SENS-082-002'
    reading_primary: float = Field(6.28, ge=0.0)
    reading_secondary: float = Field(3.24, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter02(BaseModel):
    """Filter configuration schema 2."""
    filter_id: str = 'FILT-082-2'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema03(BaseModel):
    """Validation schema 3 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(3, ge=1)
    sensor_code: str = 'SENS-082-003'
    reading_primary: float = Field(9.42, ge=0.0)
    reading_secondary: float = Field(4.85, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter03(BaseModel):
    """Filter configuration schema 3."""
    filter_id: str = 'FILT-082-3'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema04(BaseModel):
    """Validation schema 4 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(4, ge=1)
    sensor_code: str = 'SENS-082-004'
    reading_primary: float = Field(12.56, ge=0.0)
    reading_secondary: float = Field(6.47, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter04(BaseModel):
    """Filter configuration schema 4."""
    filter_id: str = 'FILT-082-4'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema05(BaseModel):
    """Validation schema 5 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(5, ge=1)
    sensor_code: str = 'SENS-082-005'
    reading_primary: float = Field(15.70, ge=0.0)
    reading_secondary: float = Field(8.09, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter05(BaseModel):
    """Filter configuration schema 5."""
    filter_id: str = 'FILT-082-5'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema06(BaseModel):
    """Validation schema 6 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(6, ge=1)
    sensor_code: str = 'SENS-082-006'
    reading_primary: float = Field(18.84, ge=0.0)
    reading_secondary: float = Field(9.71, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter06(BaseModel):
    """Filter configuration schema 6."""
    filter_id: str = 'FILT-082-6'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema07(BaseModel):
    """Validation schema 7 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(7, ge=1)
    sensor_code: str = 'SENS-082-007'
    reading_primary: float = Field(21.98, ge=0.0)
    reading_secondary: float = Field(11.33, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter07(BaseModel):
    """Filter configuration schema 7."""
    filter_id: str = 'FILT-082-7'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema08(BaseModel):
    """Validation schema 8 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(8, ge=1)
    sensor_code: str = 'SENS-082-008'
    reading_primary: float = Field(25.12, ge=0.0)
    reading_secondary: float = Field(12.94, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter08(BaseModel):
    """Filter configuration schema 8."""
    filter_id: str = 'FILT-082-8'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema09(BaseModel):
    """Validation schema 9 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(9, ge=1)
    sensor_code: str = 'SENS-082-009'
    reading_primary: float = Field(28.26, ge=0.0)
    reading_secondary: float = Field(14.56, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter09(BaseModel):
    """Filter configuration schema 9."""
    filter_id: str = 'FILT-082-9'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema10(BaseModel):
    """Validation schema 10 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(10, ge=1)
    sensor_code: str = 'SENS-082-010'
    reading_primary: float = Field(31.40, ge=0.0)
    reading_secondary: float = Field(16.18, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter10(BaseModel):
    """Filter configuration schema 10."""
    filter_id: str = 'FILT-082-10'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema11(BaseModel):
    """Validation schema 11 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(11, ge=1)
    sensor_code: str = 'SENS-082-011'
    reading_primary: float = Field(34.54, ge=0.0)
    reading_secondary: float = Field(17.80, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter11(BaseModel):
    """Filter configuration schema 11."""
    filter_id: str = 'FILT-082-11'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema12(BaseModel):
    """Validation schema 12 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(12, ge=1)
    sensor_code: str = 'SENS-082-012'
    reading_primary: float = Field(37.68, ge=0.0)
    reading_secondary: float = Field(19.42, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter12(BaseModel):
    """Filter configuration schema 12."""
    filter_id: str = 'FILT-082-12'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema13(BaseModel):
    """Validation schema 13 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(13, ge=1)
    sensor_code: str = 'SENS-082-013'
    reading_primary: float = Field(40.82, ge=0.0)
    reading_secondary: float = Field(21.03, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter13(BaseModel):
    """Filter configuration schema 13."""
    filter_id: str = 'FILT-082-13'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema14(BaseModel):
    """Validation schema 14 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(14, ge=1)
    sensor_code: str = 'SENS-082-014'
    reading_primary: float = Field(43.96, ge=0.0)
    reading_secondary: float = Field(22.65, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter14(BaseModel):
    """Filter configuration schema 14."""
    filter_id: str = 'FILT-082-14'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema15(BaseModel):
    """Validation schema 15 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(15, ge=1)
    sensor_code: str = 'SENS-082-015'
    reading_primary: float = Field(47.10, ge=0.0)
    reading_secondary: float = Field(24.27, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter15(BaseModel):
    """Filter configuration schema 15."""
    filter_id: str = 'FILT-082-15'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema16(BaseModel):
    """Validation schema 16 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(16, ge=1)
    sensor_code: str = 'SENS-082-016'
    reading_primary: float = Field(50.24, ge=0.0)
    reading_secondary: float = Field(25.89, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter16(BaseModel):
    """Filter configuration schema 16."""
    filter_id: str = 'FILT-082-16'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema17(BaseModel):
    """Validation schema 17 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(17, ge=1)
    sensor_code: str = 'SENS-082-017'
    reading_primary: float = Field(53.38, ge=0.0)
    reading_secondary: float = Field(27.51, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter17(BaseModel):
    """Filter configuration schema 17."""
    filter_id: str = 'FILT-082-17'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema18(BaseModel):
    """Validation schema 18 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(18, ge=1)
    sensor_code: str = 'SENS-082-018'
    reading_primary: float = Field(56.52, ge=0.0)
    reading_secondary: float = Field(29.12, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter18(BaseModel):
    """Filter configuration schema 18."""
    filter_id: str = 'FILT-082-18'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema19(BaseModel):
    """Validation schema 19 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(19, ge=1)
    sensor_code: str = 'SENS-082-019'
    reading_primary: float = Field(59.66, ge=0.0)
    reading_secondary: float = Field(30.74, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter19(BaseModel):
    """Filter configuration schema 19."""
    filter_id: str = 'FILT-082-19'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema20(BaseModel):
    """Validation schema 20 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(20, ge=1)
    sensor_code: str = 'SENS-082-020'
    reading_primary: float = Field(62.80, ge=0.0)
    reading_secondary: float = Field(32.36, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter20(BaseModel):
    """Filter configuration schema 20."""
    filter_id: str = 'FILT-082-20'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema21(BaseModel):
    """Validation schema 21 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(21, ge=1)
    sensor_code: str = 'SENS-082-021'
    reading_primary: float = Field(65.94, ge=0.0)
    reading_secondary: float = Field(33.98, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter21(BaseModel):
    """Filter configuration schema 21."""
    filter_id: str = 'FILT-082-21'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema22(BaseModel):
    """Validation schema 22 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(22, ge=1)
    sensor_code: str = 'SENS-082-022'
    reading_primary: float = Field(69.08, ge=0.0)
    reading_secondary: float = Field(35.60, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter22(BaseModel):
    """Filter configuration schema 22."""
    filter_id: str = 'FILT-082-22'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema23(BaseModel):
    """Validation schema 23 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(23, ge=1)
    sensor_code: str = 'SENS-082-023'
    reading_primary: float = Field(72.22, ge=0.0)
    reading_secondary: float = Field(37.21, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter23(BaseModel):
    """Filter configuration schema 23."""
    filter_id: str = 'FILT-082-23'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema24(BaseModel):
    """Validation schema 24 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(24, ge=1)
    sensor_code: str = 'SENS-082-024'
    reading_primary: float = Field(75.36, ge=0.0)
    reading_secondary: float = Field(38.83, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter24(BaseModel):
    """Filter configuration schema 24."""
    filter_id: str = 'FILT-082-24'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema25(BaseModel):
    """Validation schema 25 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(25, ge=1)
    sensor_code: str = 'SENS-082-025'
    reading_primary: float = Field(78.50, ge=0.0)
    reading_secondary: float = Field(40.45, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter25(BaseModel):
    """Filter configuration schema 25."""
    filter_id: str = 'FILT-082-25'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema26(BaseModel):
    """Validation schema 26 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(26, ge=1)
    sensor_code: str = 'SENS-082-026'
    reading_primary: float = Field(81.64, ge=0.0)
    reading_secondary: float = Field(42.07, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter26(BaseModel):
    """Filter configuration schema 26."""
    filter_id: str = 'FILT-082-26'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema27(BaseModel):
    """Validation schema 27 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(27, ge=1)
    sensor_code: str = 'SENS-082-027'
    reading_primary: float = Field(84.78, ge=0.0)
    reading_secondary: float = Field(43.69, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter27(BaseModel):
    """Filter configuration schema 27."""
    filter_id: str = 'FILT-082-27'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema28(BaseModel):
    """Validation schema 28 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(28, ge=1)
    sensor_code: str = 'SENS-082-028'
    reading_primary: float = Field(87.92, ge=0.0)
    reading_secondary: float = Field(45.30, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter28(BaseModel):
    """Filter configuration schema 28."""
    filter_id: str = 'FILT-082-28'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema29(BaseModel):
    """Validation schema 29 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(29, ge=1)
    sensor_code: str = 'SENS-082-029'
    reading_primary: float = Field(91.06, ge=0.0)
    reading_secondary: float = Field(46.92, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter29(BaseModel):
    """Filter configuration schema 29."""
    filter_id: str = 'FILT-082-29'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema30(BaseModel):
    """Validation schema 30 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(30, ge=1)
    sensor_code: str = 'SENS-082-030'
    reading_primary: float = Field(94.20, ge=0.0)
    reading_secondary: float = Field(48.54, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter30(BaseModel):
    """Filter configuration schema 30."""
    filter_id: str = 'FILT-082-30'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema31(BaseModel):
    """Validation schema 31 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(31, ge=1)
    sensor_code: str = 'SENS-082-031'
    reading_primary: float = Field(97.34, ge=0.0)
    reading_secondary: float = Field(50.16, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter31(BaseModel):
    """Filter configuration schema 31."""
    filter_id: str = 'FILT-082-31'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema32(BaseModel):
    """Validation schema 32 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(32, ge=1)
    sensor_code: str = 'SENS-082-032'
    reading_primary: float = Field(100.48, ge=0.0)
    reading_secondary: float = Field(51.78, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter32(BaseModel):
    """Filter configuration schema 32."""
    filter_id: str = 'FILT-082-32'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema33(BaseModel):
    """Validation schema 33 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(33, ge=1)
    sensor_code: str = 'SENS-082-033'
    reading_primary: float = Field(103.62, ge=0.0)
    reading_secondary: float = Field(53.39, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter33(BaseModel):
    """Filter configuration schema 33."""
    filter_id: str = 'FILT-082-33'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema34(BaseModel):
    """Validation schema 34 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(34, ge=1)
    sensor_code: str = 'SENS-082-034'
    reading_primary: float = Field(106.76, ge=0.0)
    reading_secondary: float = Field(55.01, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter34(BaseModel):
    """Filter configuration schema 34."""
    filter_id: str = 'FILT-082-34'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema35(BaseModel):
    """Validation schema 35 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(35, ge=1)
    sensor_code: str = 'SENS-082-035'
    reading_primary: float = Field(109.90, ge=0.0)
    reading_secondary: float = Field(56.63, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter35(BaseModel):
    """Filter configuration schema 35."""
    filter_id: str = 'FILT-082-35'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema36(BaseModel):
    """Validation schema 36 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(36, ge=1)
    sensor_code: str = 'SENS-082-036'
    reading_primary: float = Field(113.04, ge=0.0)
    reading_secondary: float = Field(58.25, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter36(BaseModel):
    """Filter configuration schema 36."""
    filter_id: str = 'FILT-082-36'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema37(BaseModel):
    """Validation schema 37 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(37, ge=1)
    sensor_code: str = 'SENS-082-037'
    reading_primary: float = Field(116.18, ge=0.0)
    reading_secondary: float = Field(59.87, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter37(BaseModel):
    """Filter configuration schema 37."""
    filter_id: str = 'FILT-082-37'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema38(BaseModel):
    """Validation schema 38 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(38, ge=1)
    sensor_code: str = 'SENS-082-038'
    reading_primary: float = Field(119.32, ge=0.0)
    reading_secondary: float = Field(61.48, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter38(BaseModel):
    """Filter configuration schema 38."""
    filter_id: str = 'FILT-082-38'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema39(BaseModel):
    """Validation schema 39 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(39, ge=1)
    sensor_code: str = 'SENS-082-039'
    reading_primary: float = Field(122.46, ge=0.0)
    reading_secondary: float = Field(63.10, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter39(BaseModel):
    """Filter configuration schema 39."""
    filter_id: str = 'FILT-082-39'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class CitySoundscapeTranquilityAcousticMapTelemetrySchema40(BaseModel):
    """Validation schema 40 for City Soundscape Tranquility Acoustic Map."""
    sequence_id: int = Field(40, ge=1)
    sensor_code: str = 'SENS-082-040'
    reading_primary: float = Field(125.60, ge=0.0)
    reading_secondary: float = Field(64.72, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class CitySoundscapeTranquilityAcousticMapAggregateFilter40(BaseModel):
    """Filter configuration schema 40."""
    filter_id: str = 'FILT-082-40'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True
