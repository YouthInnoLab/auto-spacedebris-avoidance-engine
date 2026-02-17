from fastapi import APIRouter

from app.schemas import ConjunctionInput, ConjunctionResponse, ManeuverPlanRequest, ManeuverPlanResponse
from app.services.conjunction import ConjunctionService
from app.services.planner import ManeuverPlannerService

router = APIRouter(prefix="/api/v1", tags=["events"])

conj_service = ConjunctionService()
planner_service = ManeuverPlannerService()


@router.post("/conjunctions", response_model=ConjunctionResponse)
def detect_conjunction(payload: ConjunctionInput) -> ConjunctionResponse:
    return conj_service.detect(payload)


@router.post("/maneuvers/plan", response_model=ManeuverPlanResponse)
def plan_maneuver(payload: ManeuverPlanRequest) -> ManeuverPlanResponse:
    return planner_service.plan(payload)
