from datetime import datetime
from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str = "ok"
    timestamp_utc: datetime = Field(default_factory=datetime.utcnow)
