from uuid import UUID

from fastapi import APIRouter, Depends

from src.adapters.inbound.api.schemas.predictions import PredictionResponse, PredictionRunRequest
from src.infrastructure.di_container import build_container

router = APIRouter(prefix="/predictions", tags=["predictions"])


@router.post("/run", response_model=list[PredictionResponse])
def run_prediction(request: PredictionRunRequest, container: dict[str, object] = Depends(build_container)) -> list[PredictionResponse]:
    use_case = container["predict_skill_demand"]
    return use_case.execute(request)


@router.get("/{skill_id}", response_model=list[PredictionResponse])
def get_latest_prediction(skill_id: UUID, container: dict[str, object] = Depends(build_container)) -> list[PredictionResponse]:
    repo = container["prediction_repo"]
    return [PredictionResponse(**prediction.__dict__) for prediction in repo.get_latest_for_skill(skill_id)]
