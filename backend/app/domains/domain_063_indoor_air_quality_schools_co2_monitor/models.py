"""Pydantic Validation Models for Indoor Air Quality Schools CO2 Monitor."""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class IndoorAirQualitySchoolsCo2MonitorBaseModel(BaseModel):
    domain_id: str = '063'
    station_name: str = Field(..., min_length=2)
    ward_id: int = Field(..., ge=1, le=100)
    operational_rating: float = Field(100.0, ge=0.0, le=100.0)

class IndoorAirQualitySchoolsCo2MonitorSummaryResponse(BaseModel):
    domain_id: str
    domain_title: str
    category: str
    total_nodes: int
    overall_health: float
    anomalies_detected: int
    last_evaluation: str

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema01(BaseModel):
    """Validation schema 1 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(1, ge=1)
    sensor_code: str = 'SENS-063-001'
    reading_primary: float = Field(3.14, ge=0.0)
    reading_secondary: float = Field(1.62, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter01(BaseModel):
    """Filter configuration schema 1."""
    filter_id: str = 'FILT-063-1'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema02(BaseModel):
    """Validation schema 2 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(2, ge=1)
    sensor_code: str = 'SENS-063-002'
    reading_primary: float = Field(6.28, ge=0.0)
    reading_secondary: float = Field(3.24, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter02(BaseModel):
    """Filter configuration schema 2."""
    filter_id: str = 'FILT-063-2'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema03(BaseModel):
    """Validation schema 3 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(3, ge=1)
    sensor_code: str = 'SENS-063-003'
    reading_primary: float = Field(9.42, ge=0.0)
    reading_secondary: float = Field(4.85, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter03(BaseModel):
    """Filter configuration schema 3."""
    filter_id: str = 'FILT-063-3'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema04(BaseModel):
    """Validation schema 4 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(4, ge=1)
    sensor_code: str = 'SENS-063-004'
    reading_primary: float = Field(12.56, ge=0.0)
    reading_secondary: float = Field(6.47, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter04(BaseModel):
    """Filter configuration schema 4."""
    filter_id: str = 'FILT-063-4'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema05(BaseModel):
    """Validation schema 5 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(5, ge=1)
    sensor_code: str = 'SENS-063-005'
    reading_primary: float = Field(15.70, ge=0.0)
    reading_secondary: float = Field(8.09, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter05(BaseModel):
    """Filter configuration schema 5."""
    filter_id: str = 'FILT-063-5'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema06(BaseModel):
    """Validation schema 6 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(6, ge=1)
    sensor_code: str = 'SENS-063-006'
    reading_primary: float = Field(18.84, ge=0.0)
    reading_secondary: float = Field(9.71, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter06(BaseModel):
    """Filter configuration schema 6."""
    filter_id: str = 'FILT-063-6'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema07(BaseModel):
    """Validation schema 7 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(7, ge=1)
    sensor_code: str = 'SENS-063-007'
    reading_primary: float = Field(21.98, ge=0.0)
    reading_secondary: float = Field(11.33, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter07(BaseModel):
    """Filter configuration schema 7."""
    filter_id: str = 'FILT-063-7'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema08(BaseModel):
    """Validation schema 8 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(8, ge=1)
    sensor_code: str = 'SENS-063-008'
    reading_primary: float = Field(25.12, ge=0.0)
    reading_secondary: float = Field(12.94, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter08(BaseModel):
    """Filter configuration schema 8."""
    filter_id: str = 'FILT-063-8'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema09(BaseModel):
    """Validation schema 9 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(9, ge=1)
    sensor_code: str = 'SENS-063-009'
    reading_primary: float = Field(28.26, ge=0.0)
    reading_secondary: float = Field(14.56, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter09(BaseModel):
    """Filter configuration schema 9."""
    filter_id: str = 'FILT-063-9'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema10(BaseModel):
    """Validation schema 10 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(10, ge=1)
    sensor_code: str = 'SENS-063-010'
    reading_primary: float = Field(31.40, ge=0.0)
    reading_secondary: float = Field(16.18, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter10(BaseModel):
    """Filter configuration schema 10."""
    filter_id: str = 'FILT-063-10'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema11(BaseModel):
    """Validation schema 11 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(11, ge=1)
    sensor_code: str = 'SENS-063-011'
    reading_primary: float = Field(34.54, ge=0.0)
    reading_secondary: float = Field(17.80, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter11(BaseModel):
    """Filter configuration schema 11."""
    filter_id: str = 'FILT-063-11'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema12(BaseModel):
    """Validation schema 12 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(12, ge=1)
    sensor_code: str = 'SENS-063-012'
    reading_primary: float = Field(37.68, ge=0.0)
    reading_secondary: float = Field(19.42, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter12(BaseModel):
    """Filter configuration schema 12."""
    filter_id: str = 'FILT-063-12'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema13(BaseModel):
    """Validation schema 13 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(13, ge=1)
    sensor_code: str = 'SENS-063-013'
    reading_primary: float = Field(40.82, ge=0.0)
    reading_secondary: float = Field(21.03, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter13(BaseModel):
    """Filter configuration schema 13."""
    filter_id: str = 'FILT-063-13'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema14(BaseModel):
    """Validation schema 14 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(14, ge=1)
    sensor_code: str = 'SENS-063-014'
    reading_primary: float = Field(43.96, ge=0.0)
    reading_secondary: float = Field(22.65, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter14(BaseModel):
    """Filter configuration schema 14."""
    filter_id: str = 'FILT-063-14'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema15(BaseModel):
    """Validation schema 15 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(15, ge=1)
    sensor_code: str = 'SENS-063-015'
    reading_primary: float = Field(47.10, ge=0.0)
    reading_secondary: float = Field(24.27, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter15(BaseModel):
    """Filter configuration schema 15."""
    filter_id: str = 'FILT-063-15'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema16(BaseModel):
    """Validation schema 16 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(16, ge=1)
    sensor_code: str = 'SENS-063-016'
    reading_primary: float = Field(50.24, ge=0.0)
    reading_secondary: float = Field(25.89, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter16(BaseModel):
    """Filter configuration schema 16."""
    filter_id: str = 'FILT-063-16'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema17(BaseModel):
    """Validation schema 17 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(17, ge=1)
    sensor_code: str = 'SENS-063-017'
    reading_primary: float = Field(53.38, ge=0.0)
    reading_secondary: float = Field(27.51, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter17(BaseModel):
    """Filter configuration schema 17."""
    filter_id: str = 'FILT-063-17'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema18(BaseModel):
    """Validation schema 18 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(18, ge=1)
    sensor_code: str = 'SENS-063-018'
    reading_primary: float = Field(56.52, ge=0.0)
    reading_secondary: float = Field(29.12, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter18(BaseModel):
    """Filter configuration schema 18."""
    filter_id: str = 'FILT-063-18'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema19(BaseModel):
    """Validation schema 19 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(19, ge=1)
    sensor_code: str = 'SENS-063-019'
    reading_primary: float = Field(59.66, ge=0.0)
    reading_secondary: float = Field(30.74, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter19(BaseModel):
    """Filter configuration schema 19."""
    filter_id: str = 'FILT-063-19'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema20(BaseModel):
    """Validation schema 20 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(20, ge=1)
    sensor_code: str = 'SENS-063-020'
    reading_primary: float = Field(62.80, ge=0.0)
    reading_secondary: float = Field(32.36, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter20(BaseModel):
    """Filter configuration schema 20."""
    filter_id: str = 'FILT-063-20'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema21(BaseModel):
    """Validation schema 21 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(21, ge=1)
    sensor_code: str = 'SENS-063-021'
    reading_primary: float = Field(65.94, ge=0.0)
    reading_secondary: float = Field(33.98, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter21(BaseModel):
    """Filter configuration schema 21."""
    filter_id: str = 'FILT-063-21'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema22(BaseModel):
    """Validation schema 22 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(22, ge=1)
    sensor_code: str = 'SENS-063-022'
    reading_primary: float = Field(69.08, ge=0.0)
    reading_secondary: float = Field(35.60, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter22(BaseModel):
    """Filter configuration schema 22."""
    filter_id: str = 'FILT-063-22'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema23(BaseModel):
    """Validation schema 23 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(23, ge=1)
    sensor_code: str = 'SENS-063-023'
    reading_primary: float = Field(72.22, ge=0.0)
    reading_secondary: float = Field(37.21, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter23(BaseModel):
    """Filter configuration schema 23."""
    filter_id: str = 'FILT-063-23'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema24(BaseModel):
    """Validation schema 24 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(24, ge=1)
    sensor_code: str = 'SENS-063-024'
    reading_primary: float = Field(75.36, ge=0.0)
    reading_secondary: float = Field(38.83, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter24(BaseModel):
    """Filter configuration schema 24."""
    filter_id: str = 'FILT-063-24'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema25(BaseModel):
    """Validation schema 25 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(25, ge=1)
    sensor_code: str = 'SENS-063-025'
    reading_primary: float = Field(78.50, ge=0.0)
    reading_secondary: float = Field(40.45, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter25(BaseModel):
    """Filter configuration schema 25."""
    filter_id: str = 'FILT-063-25'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema26(BaseModel):
    """Validation schema 26 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(26, ge=1)
    sensor_code: str = 'SENS-063-026'
    reading_primary: float = Field(81.64, ge=0.0)
    reading_secondary: float = Field(42.07, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter26(BaseModel):
    """Filter configuration schema 26."""
    filter_id: str = 'FILT-063-26'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema27(BaseModel):
    """Validation schema 27 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(27, ge=1)
    sensor_code: str = 'SENS-063-027'
    reading_primary: float = Field(84.78, ge=0.0)
    reading_secondary: float = Field(43.69, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter27(BaseModel):
    """Filter configuration schema 27."""
    filter_id: str = 'FILT-063-27'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema28(BaseModel):
    """Validation schema 28 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(28, ge=1)
    sensor_code: str = 'SENS-063-028'
    reading_primary: float = Field(87.92, ge=0.0)
    reading_secondary: float = Field(45.30, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter28(BaseModel):
    """Filter configuration schema 28."""
    filter_id: str = 'FILT-063-28'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema29(BaseModel):
    """Validation schema 29 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(29, ge=1)
    sensor_code: str = 'SENS-063-029'
    reading_primary: float = Field(91.06, ge=0.0)
    reading_secondary: float = Field(46.92, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter29(BaseModel):
    """Filter configuration schema 29."""
    filter_id: str = 'FILT-063-29'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema30(BaseModel):
    """Validation schema 30 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(30, ge=1)
    sensor_code: str = 'SENS-063-030'
    reading_primary: float = Field(94.20, ge=0.0)
    reading_secondary: float = Field(48.54, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter30(BaseModel):
    """Filter configuration schema 30."""
    filter_id: str = 'FILT-063-30'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema31(BaseModel):
    """Validation schema 31 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(31, ge=1)
    sensor_code: str = 'SENS-063-031'
    reading_primary: float = Field(97.34, ge=0.0)
    reading_secondary: float = Field(50.16, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter31(BaseModel):
    """Filter configuration schema 31."""
    filter_id: str = 'FILT-063-31'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema32(BaseModel):
    """Validation schema 32 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(32, ge=1)
    sensor_code: str = 'SENS-063-032'
    reading_primary: float = Field(100.48, ge=0.0)
    reading_secondary: float = Field(51.78, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter32(BaseModel):
    """Filter configuration schema 32."""
    filter_id: str = 'FILT-063-32'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema33(BaseModel):
    """Validation schema 33 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(33, ge=1)
    sensor_code: str = 'SENS-063-033'
    reading_primary: float = Field(103.62, ge=0.0)
    reading_secondary: float = Field(53.39, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter33(BaseModel):
    """Filter configuration schema 33."""
    filter_id: str = 'FILT-063-33'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema34(BaseModel):
    """Validation schema 34 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(34, ge=1)
    sensor_code: str = 'SENS-063-034'
    reading_primary: float = Field(106.76, ge=0.0)
    reading_secondary: float = Field(55.01, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter34(BaseModel):
    """Filter configuration schema 34."""
    filter_id: str = 'FILT-063-34'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema35(BaseModel):
    """Validation schema 35 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(35, ge=1)
    sensor_code: str = 'SENS-063-035'
    reading_primary: float = Field(109.90, ge=0.0)
    reading_secondary: float = Field(56.63, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter35(BaseModel):
    """Filter configuration schema 35."""
    filter_id: str = 'FILT-063-35'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema36(BaseModel):
    """Validation schema 36 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(36, ge=1)
    sensor_code: str = 'SENS-063-036'
    reading_primary: float = Field(113.04, ge=0.0)
    reading_secondary: float = Field(58.25, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter36(BaseModel):
    """Filter configuration schema 36."""
    filter_id: str = 'FILT-063-36'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema37(BaseModel):
    """Validation schema 37 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(37, ge=1)
    sensor_code: str = 'SENS-063-037'
    reading_primary: float = Field(116.18, ge=0.0)
    reading_secondary: float = Field(59.87, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter37(BaseModel):
    """Filter configuration schema 37."""
    filter_id: str = 'FILT-063-37'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema38(BaseModel):
    """Validation schema 38 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(38, ge=1)
    sensor_code: str = 'SENS-063-038'
    reading_primary: float = Field(119.32, ge=0.0)
    reading_secondary: float = Field(61.48, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter38(BaseModel):
    """Filter configuration schema 38."""
    filter_id: str = 'FILT-063-38'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema39(BaseModel):
    """Validation schema 39 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(39, ge=1)
    sensor_code: str = 'SENS-063-039'
    reading_primary: float = Field(122.46, ge=0.0)
    reading_secondary: float = Field(63.10, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter39(BaseModel):
    """Filter configuration schema 39."""
    filter_id: str = 'FILT-063-39'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True

class IndoorAirQualitySchoolsCo2MonitorTelemetrySchema40(BaseModel):
    """Validation schema 40 for Indoor Air Quality Schools CO2 Monitor."""
    sequence_id: int = Field(40, ge=1)
    sensor_code: str = 'SENS-063-040'
    reading_primary: float = Field(125.60, ge=0.0)
    reading_secondary: float = Field(64.72, ge=0.0)
    tolerance_band: float = 0.05
    operational_flag: str = 'NORMAL'
    calibration_valid: bool = True
    created_at: Optional[str] = None

class IndoorAirQualitySchoolsCo2MonitorAggregateFilter40(BaseModel):
    """Filter configuration schema 40."""
    filter_id: str = 'FILT-063-40'
    min_threshold: float = 10.0
    max_threshold: float = 95.0
    include_anomalies: bool = False
    sort_ascending: bool = True
