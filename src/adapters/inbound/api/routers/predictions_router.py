from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends

from src.infrastructure.security import get_current_user
from src.adapters.inbound.api.schemas.predictions import PredictionResponse, PredictionRunRequest
from src.infrastructure.di_container import build_container

router = APIRouter(prefix="/predictions", tags=["predictions"])


@router.post("/run", response_model=list[PredictionResponse])
def run_prediction(
    request: PredictionRunRequest, 
    current_user: Annotated[str, Depends(get_current_user)],
    container: dict[str, object] = Depends(build_container)
) -> list[PredictionResponse]:
    cache = container["cache"]
    cache_key = f"prediction_{request.skill_id}_{request.horizon}"
    
    # Intentar obtener de la caché
    cached_data = cache.get(cache_key)
    if cached_data:
        return [PredictionResponse(**p) for p in cached_data]
    
    use_case = container["predict_skill_demand"]
    results = use_case.execute(request)
    
    # Guardar en caché
    cache.set(cache_key, [r.dict() for r in results])
    
    return results


@router.get("/{skill_id}", response_model=list[PredictionResponse])
def get_latest_prediction(skill_id: UUID, container: dict[str, object] = Depends(build_container)) -> list[PredictionResponse]:
    repo = container["prediction_repo"]
    return [PredictionResponse(**prediction.__dict__) for prediction in repo.get_latest_for_skill(skill_id)]
