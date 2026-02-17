from app.db import db
from app.schemas import IngestTLERequest, IngestTLEResponse


class TLEIngestionService:
    def ingest(self, request: IngestTLERequest) -> IngestTLEResponse:
        for item in request.objects:
            db.tles[item.object_id] = item
        return IngestTLEResponse(accepted_count=len(request.objects))
