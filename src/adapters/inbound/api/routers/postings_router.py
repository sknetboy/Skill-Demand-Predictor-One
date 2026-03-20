from typing import Annotated
from fastapi import APIRouter, Depends, status

from src.infrastructure.security import get_current_user
from src.adapters.inbound.api.schemas.postings import IngestPostingsRequest, IngestPostingsResponse
from src.infrastructure.di_container import build_container

router = APIRouter(prefix="/postings", tags=["postings"])


@router.post("/ingest", response_model=IngestPostingsResponse, status_code=status.HTTP_201_CREATED)
def ingest_postings(
    request: IngestPostingsRequest, 
    current_user: Annotated[str, Depends(get_current_user)],
    container: dict[str, object] = Depends(build_container)
) -> IngestPostingsResponse:
    use_case = container["ingest_job_postings"]
    ingested = use_case.execute(request.items)
    return IngestPostingsResponse(ingested=ingested)
