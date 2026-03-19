from uuid import UUID

from fastapi import APIRouter, Depends, Query

from src.adapters.inbound.api.schemas.skills import SkillResponse
from src.infrastructure.di_container import build_container

router = APIRouter(prefix="/skills", tags=["skills"])


@router.get("", response_model=list[SkillResponse])
def list_skills(
    category: str | None = None,
    country: str | None = None,
    industry: str | None = None,
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    container: dict[str, object] = Depends(build_container),
) -> list[SkillResponse]:
    repo = container["skill_repo"]
    skills = repo.list(filters={k: v for k, v in {"category": category, "country": country, "industry": industry}.items() if v}, limit=limit, offset=offset)
    return [SkillResponse(**skill.__dict__) for skill in skills]


@router.get("/{skill_id}/trend", response_model=SkillResponse)
def get_skill_trend(skill_id: UUID, container: dict[str, object] = Depends(build_container)) -> SkillResponse:
    repo = container["skill_repo"]
    skill = repo.get_by_id(skill_id)
    return SkillResponse(**skill.__dict__)
