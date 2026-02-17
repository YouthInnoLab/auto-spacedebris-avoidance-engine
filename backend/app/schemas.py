from __future__ import annotations

from datetime import datetime, timedelta
from typing import List

from pydantic import BaseModel, Field


class TLEObject(BaseModel):
    object_id: str
    line1: str
    line2: str
    source: str = "manual"


class IngestTLERequest(BaseModel):
    objects: List[TLEObject]


class IngestTLEResponse(BaseModel):
    accepted_count: int


class PropagationRequest(BaseModel):
    object_id: str
    line1: str
    line2: str
    start_time_utc: datetime
    duration_minutes: int = 90
    step_seconds: int = 60


class EphemerisPoint(BaseModel):
    timestamp_utc: datetime
    position_km: List[float]
    velocity_km_s: List[float]


class PropagationResponse(BaseModel):
    object_id: str
    points: List[EphemerisPoint]


class ConjunctionInput(BaseModel):
    primary_object_id: str
    primary_track: List[EphemerisPoint]
    secondary_object_id: str
    secondary_track: List[EphemerisPoint]


class ConjunctionEvent(BaseModel):
    primary_object_id: str
    secondary_object_id: str
    tca_utc: datetime
    min_distance_m: float
    risk_score: float


class ConjunctionResponse(BaseModel):
    event: ConjunctionEvent | None


class ManeuverPlanRequest(BaseModel):
    event: ConjunctionEvent
    max_delta_v_m_s: float = 5.0


class BurnVector(BaseModel):
    radial_m_s: float
    along_track_m_s: float
    cross_track_m_s: float


class ManeuverPlanResponse(BaseModel):
    strategy: str
    burn: BurnVector
    estimated_fuel_kg: float
    expected_miss_distance_gain_m: float
    rationale: str
