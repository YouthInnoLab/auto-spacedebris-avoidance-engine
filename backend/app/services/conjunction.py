from __future__ import annotations

from math import sqrt

from app.core.config import settings
from app.schemas import ConjunctionEvent, ConjunctionInput, ConjunctionResponse


class ConjunctionService:
    def detect(self, payload: ConjunctionInput) -> ConjunctionResponse:
        min_distance_m = float("inf")
        tca = None

        for p1, p2 in zip(payload.primary_track, payload.secondary_track):
            dx = (p1.position_km[0] - p2.position_km[0]) * 1000
            dy = (p1.position_km[1] - p2.position_km[1]) * 1000
            dz = (p1.position_km[2] - p2.position_km[2]) * 1000
            d = sqrt(dx * dx + dy * dy + dz * dz)
            if d < min_distance_m:
                min_distance_m = d
                tca = p1.timestamp_utc

        if tca is None or min_distance_m > settings.conjunction_distance_threshold_m:
            return ConjunctionResponse(event=None)

        threshold = max(settings.conjunction_distance_threshold_m, 1.0)
        risk = max(0.0, min(1.0, 1.0 - (min_distance_m / threshold)))

        return ConjunctionResponse(
            event=ConjunctionEvent(
                primary_object_id=payload.primary_object_id,
                secondary_object_id=payload.secondary_object_id,
                tca_utc=tca,
                min_distance_m=min_distance_m,
                risk_score=risk,
            )
        )
