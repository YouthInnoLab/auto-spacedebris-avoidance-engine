from fastapi import APIRouter

from app.schemas import IngestTLERequest, IngestTLEResponse, PropagationRequest, PropagationResponse
from app.services.propagation import PropagationService
from app.services.tle import TLEIngestionService

router = APIRouter(prefix="/api/v1", tags=["objects"])

tle_service = TLEIngestionService()
prop_service = PropagationService()


@router.post("/tle/ingest", response_model=IngestTLEResponse)
def ingest_tle(payload: IngestTLERequest) -> IngestTLEResponse:
    return tle_service.ingest(payload)


@router.post("/propagate", response_model=PropagationResponse)
def propagate(payload: PropagationRequest) -> PropagationResponse:
    return prop_service.propagate(payload)
