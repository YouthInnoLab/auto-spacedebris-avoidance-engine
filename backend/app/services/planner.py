from __future__ import annotations

from app.schemas import BurnVector, ManeuverPlanRequest, ManeuverPlanResponse


class ManeuverPlannerService:
    """Deterministic fallback planner.

    Replace this with RL policy inference once training pipeline is integrated.
    """

    def plan(self, payload: ManeuverPlanRequest) -> ManeuverPlanResponse:
        severity = max(0.0, min(1.0, payload.event.risk_score))
        delta_v = min(payload.max_delta_v_m_s, 0.5 + 2.5 * severity)

        burn = BurnVector(
            radial_m_s=0.05 * delta_v,
            along_track_m_s=0.9 * delta_v,
            cross_track_m_s=0.05 * delta_v,
        )

        fuel = 0.02 * delta_v
        gain = payload.event.min_distance_m * (0.7 + severity)

        return ManeuverPlanResponse(
            strategy="deterministic_fallback_v1",
            burn=burn,
            estimated_fuel_kg=fuel,
            expected_miss_distance_gain_m=gain,
            rationale="Risk-proportional along-track bias with bounded delta-v.",
        )
