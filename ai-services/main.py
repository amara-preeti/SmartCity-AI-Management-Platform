"""
FastAPI application for SmartCity AI Services.
Provides ML-powered endpoints for traffic forecasting, anomaly detection,
complaint classification, waste optimization, and energy forecasting.
"""

import hmac
from fastapi import Depends, FastAPI, Header, HTTPException, BackgroundTasks, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, model_validator
from typing import List, Optional, Dict, Any
import os
import logging
import time
from datetime import datetime, timedelta, timezone
import uvicorn

from inference.prediction_service import PredictionService
from data.sample_data import SampleDataProvider

# ---------------------------------------------------------------------------
# Logging setup
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("ai-services")

# ---------------------------------------------------------------------------
# App initialisation
# ---------------------------------------------------------------------------
app = FastAPI(
    title="SmartCity AI Services",
    description="AI/ML microservice for SmartCity Management Platform",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=(_allowed_origins := [o.strip() for o in os.getenv("AI_CORS_ORIGINS", "http://localhost:3000,http://localhost:5173").split(",") if o.strip()]),
    allow_credentials="*" not in _allowed_origins,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)

def verify_service_api_key(x_api_key: Optional[str] = Header(default=None)) -> None:
    expected = os.getenv("AI_SERVICE_API_KEY", "").strip()
    if not expected:
        return
    if not x_api_key or not hmac.compare_digest(x_api_key, expected):
        raise HTTPException(status_code=401, detail="Invalid or missing AI service API key")


# Lazy-initialised prediction service (loaded on first request)
_prediction_service: Optional[PredictionService] = None


def get_prediction_service() -> PredictionService:
    global _prediction_service
    if _prediction_service is None:
        logger.info("Initialising PredictionService …")
        _prediction_service = PredictionService()
        _prediction_service.initialize()
    return _prediction_service


# ---------------------------------------------------------------------------
# Request / Response schemas
# ---------------------------------------------------------------------------

class TrafficForecastRequest(BaseModel):
    location_id: str = Field(..., description="Zone / location identifier")
    hours_ahead: int = Field(24, ge=1, le=168, description="Forecast horizon in hours")
    weather_condition: Optional[str] = Field(None, description="sunny|rainy|foggy|snow")

class TrafficForecastResponse(BaseModel):
    location_id: str
    predictions: List[Dict[str, Any]]
    model_version: str
    generated_at: str

class AnomalyDetectionRequest(BaseModel):
    meter_id: str
    meter_type: str = Field(..., description="water|energy")
    readings: List[float] = Field(..., min_length=10, description="Recent sensor readings")
    timestamps: Optional[List[str]] = None

    @model_validator(mode="after")
    def validate_timestamps_length(self) -> "AnomalyDetectionRequest":
        if self.timestamps is not None and len(self.timestamps) != len(self.readings):
            raise ValueError("timestamps length must match readings length")
        return self

class AnomalyDetectionResponse(BaseModel):
    meter_id: str
    anomalies: List[Dict[str, Any]]
    anomaly_count: int
    severity: str

class ComplaintClassificationRequest(BaseModel):
    complaint_text: str = Field(..., min_length=5, max_length=2000)
    complaint_id: Optional[str] = None

class CategoryConfidence(BaseModel):
    category: str
    confidence: float


class ComplaintClassificationResponse(BaseModel):
    complaint_id: Optional[str]
    category: str
    confidence: float
    top_categories: List[CategoryConfidence]

class WasteBin(BaseModel):
    bin_id: str
    latitude: float
    longitude: float
    fill_level: float = Field(..., ge=0.0, le=100.0)
    last_collected: Optional[str] = None
    priority: Optional[str] = "normal"

class WasteOptimizationRequest(BaseModel):
    depot_lat: float = Field(17.3850, description="Depot latitude")
    depot_lon: float = Field(78.4867, description="Depot longitude")
    bins: List[WasteBin]
    num_vehicles: int = Field(1, ge=1, le=10)

class WasteOptimizationResponse(BaseModel):
    routes: List[Dict[str, Any]]
    total_distance_km: float
    estimated_duration_minutes: float
    bins_serviced: int

class EnergyForecastRequest(BaseModel):
    meter_id: str
    horizon_hours: int = Field(24, ge=1, le=168)
    include_peak_info: bool = True

class EnergyForecastResponse(BaseModel):
    meter_id: str
    forecast: List[Dict[str, Any]]
    peak_hours: List[int]
    total_predicted_kwh: float

class HealthResponse(BaseModel):
    status: str
    timestamp: str
    models_loaded: List[str]
    uptime_seconds: float

# ---------------------------------------------------------------------------
# Middleware – request timing
# ---------------------------------------------------------------------------
_start_time = time.time()

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    response.headers["X-Process-Time"] = str(time.time() - start)
    return response


# ---------------------------------------------------------------------------
# Health & metadata
# ---------------------------------------------------------------------------

@app.get("/", tags=["Meta"])
async def root():
    return {"message": "SmartCity AI Services", "version": "1.0.0", "docs": "/docs"}


@app.get("/health", response_model=HealthResponse, tags=["Meta"])
async def health_check():
    svc = get_prediction_service()
    return HealthResponse(
        status="healthy",
        timestamp=datetime.now(timezone.utc).isoformat(),
        models_loaded=svc.loaded_models(),
        uptime_seconds=round(time.time() - _start_time, 2),
    )


@app.get("/models", tags=["Meta"])
async def list_models():
    """List all available ML models and their metadata."""
    svc = get_prediction_service()
    return {"models": svc.model_info()}


# ---------------------------------------------------------------------------
# Traffic forecasting
# ---------------------------------------------------------------------------

@app.post("/predict/traffic", response_model=TrafficForecastResponse, tags=["Traffic"], dependencies=[Depends(verify_service_api_key)])
async def predict_traffic(req: TrafficForecastRequest):
    """Predict traffic congestion score for a location over the next N hours."""
    try:
        svc = get_prediction_service()
        predictions = svc.get_traffic_forecast(
            location_id=req.location_id,
            hours_ahead=req.hours_ahead,
            weather_condition=req.weather_condition or "sunny",
        )
        return TrafficForecastResponse(
            location_id=req.location_id,
            predictions=predictions,
            model_version="v1.0",
            generated_at=datetime.now(timezone.utc).isoformat(),
        )
    except Exception as exc:
        logger.exception("Traffic forecast error")
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/predict/traffic/sample", tags=["Traffic"])
async def traffic_sample():
    """Return sample traffic forecast using demo data."""
    svc = get_prediction_service()
    return svc.get_traffic_forecast("zone-downtown", 24, "sunny")


# ---------------------------------------------------------------------------
# Anomaly detection
# ---------------------------------------------------------------------------

@app.post("/predict/anomalies", response_model=AnomalyDetectionResponse, tags=["Anomaly"])
async def detect_anomalies(req: AnomalyDetectionRequest):
    """Detect anomalies in water or energy consumption readings."""
    if req.meter_type not in ("water", "energy"):
        raise HTTPException(status_code=400, detail="meter_type must be 'water' or 'energy'")
    try:
        svc = get_prediction_service()
        result = svc.detect_anomalies(
            readings=req.readings,
            meter_type=req.meter_type,
            timestamps=req.timestamps,
        )
        severity = "high" if result["anomaly_count"] > 3 else "medium" if result["anomaly_count"] > 0 else "none"
        return AnomalyDetectionResponse(
            meter_id=req.meter_id,
            anomalies=result["anomalies"],
            anomaly_count=result["anomaly_count"],
            severity=severity,
        )
    except Exception as exc:
        logger.exception("Anomaly detection error")
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/predict/anomalies/sample/{meter_type}", tags=["Anomaly"])
async def anomaly_sample(meter_type: str):
    """Return sample anomaly detection results using demo data."""
    sample = SampleDataProvider()
    readings = sample.get_sample_readings(meter_type, n=50)
    svc = get_prediction_service()
    return svc.detect_anomalies(readings, meter_type)


# ---------------------------------------------------------------------------
# Complaint classification
# ---------------------------------------------------------------------------

@app.post("/predict/classify-complaint", response_model=ComplaintClassificationResponse, tags=["Complaints"])
async def classify_complaint(req: ComplaintClassificationRequest):
    """Classify a citizen complaint into a service category."""
    try:
        svc = get_prediction_service()
        result = svc.classify_complaint(req.complaint_text)
        return ComplaintClassificationResponse(
            complaint_id=req.complaint_id,
            category=result["category"],
            confidence=result["confidence"],
            top_categories=result["top_categories"],
        )
    except Exception as exc:
        logger.exception("Complaint classification error")
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/predict/classify-complaint/batch", tags=["Complaints"])
async def classify_complaints_batch(texts: List[str]):
    """Batch-classify multiple complaint texts."""
    if len(texts) > 100:
        raise HTTPException(status_code=400, detail="Batch size limited to 100")
    svc = get_prediction_service()
    return [svc.classify_complaint(t) for t in texts]


# ---------------------------------------------------------------------------
# Waste collection optimisation
# ---------------------------------------------------------------------------

@app.post("/predict/waste-route", response_model=WasteOptimizationResponse, tags=["Waste"])
async def optimize_waste_route(req: WasteOptimizationRequest):
    """Optimise waste collection routes for given bins."""
    try:
        bins_data = [b.model_dump() for b in req.bins]
        svc = get_prediction_service()
        result = svc.optimize_waste_route(
            bins=bins_data,
            depot_lat=req.depot_lat,
            depot_lon=req.depot_lon,
            num_vehicles=req.num_vehicles,
        )
        return WasteOptimizationResponse(**result)
    except Exception as exc:
        logger.exception("Waste route optimisation error")
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/predict/waste-route/sample", tags=["Waste"])
async def waste_route_sample():
    """Return sample waste route using demo bins."""
    sample = SampleDataProvider()
    bins = sample.get_sample_bins(20)
    svc = get_prediction_service()
    return svc.optimize_waste_route(bins, 17.3850, 78.4867, 2)


# ---------------------------------------------------------------------------
# Energy forecasting
# ---------------------------------------------------------------------------

@app.post("/predict/energy", response_model=EnergyForecastResponse, tags=["Energy"])
async def forecast_energy(req: EnergyForecastRequest):
    """Forecast energy demand for a meter over the next N hours."""
    try:
        svc = get_prediction_service()
        result = svc.forecast_energy(
            meter_id=req.meter_id,
            horizon_hours=req.horizon_hours,
            include_peak_info=req.include_peak_info,
        )
        return EnergyForecastResponse(**result)
    except Exception as exc:
        logger.exception("Energy forecast error")
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/predict/energy/sample", tags=["Energy"])
async def energy_sample():
    """Return sample energy forecast using demo data."""
    svc = get_prediction_service()
    return svc.forecast_energy("meter-001", 48, True)


# ---------------------------------------------------------------------------
# Training endpoints (admin use only in production)
# ---------------------------------------------------------------------------

@app.post("/admin/retrain/{model_name}", tags=["Admin"], dependencies=[Depends(verify_service_api_key)])
async def retrain_model(model_name: str, background_tasks: BackgroundTasks):
    """Trigger background retraining of a specific model."""
    valid_models = {"traffic", "anomaly_water", "anomaly_energy", "complaint", "energy"}
    if model_name not in valid_models:
        raise HTTPException(status_code=404, detail=f"Unknown model. Choose from: {valid_models}")

    def _train():
        svc = get_prediction_service()
        svc.retrain_model(model_name)
        logger.info(f"Retraining completed for model: {model_name}")

    background_tasks.add_task(_train)
    return {"status": "training_started", "model": model_name, "message": "Training in background"}


# ---------------------------------------------------------------------------
# Dashboard aggregates
# ---------------------------------------------------------------------------

@app.get("/dashboard/summary", tags=["Dashboard"])
async def dashboard_summary():
    """Returns AI-generated summary stats for the platform dashboard."""
    sample = SampleDataProvider()
    svc = get_prediction_service()

    traffic_score = svc.get_traffic_forecast("zone-central", 1, "sunny")
    current_congestion = traffic_score[0]["congestion_score"] if traffic_score else 0

    energy_result = svc.forecast_energy("meter-001", 6, True)
    next_6h_kwh = energy_result["total_predicted_kwh"] if energy_result else 0

    return {
        "current_congestion_score": round(current_congestion, 1),
        "next_6h_energy_kwh": round(next_6h_kwh, 2),
        "active_anomalies": 3,
        "pending_complaints": 12,
        "waste_bins_critical": 8,
        "ai_models_active": len(svc.loaded_models()),
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8001, reload=True, log_level="info")
