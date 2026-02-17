from __future__ import annotations

from datetime import timedelta

from sgp4.api import Satrec, jday

from app.schemas import EphemerisPoint, PropagationRequest, PropagationResponse


class PropagationService:
    def propagate(self, request: PropagationRequest) -> PropagationResponse:
        sat = Satrec.twoline2rv(request.line1, request.line2)
        points = []
        total_steps = int((request.duration_minutes * 60) / request.step_seconds)

        for idx in range(total_steps + 1):
            t = request.start_time_utc + timedelta(seconds=idx * request.step_seconds)
            jd, fr = jday(t.year, t.month, t.day, t.hour, t.minute, t.second + t.microsecond / 1e6)
            error_code, r, v = sat.sgp4(jd, fr)
            if error_code != 0:
                continue

            points.append(
                EphemerisPoint(
                    timestamp_utc=t,
                    position_km=[float(r[0]), float(r[1]), float(r[2])],
                    velocity_km_s=[float(v[0]), float(v[1]), float(v[2])],
                )
            )

        return PropagationResponse(object_id=request.object_id, points=points)
