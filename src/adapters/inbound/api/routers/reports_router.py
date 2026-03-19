from fastapi import APIRouter, Depends, Query

from src.application.dtos.skill_trend_dto import SkillTrendDTO
from src.infrastructure.di_container import build_container

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/emerging", response_model=list[SkillTrendDTO])
def emerging_skills(periods: int = Query(default=4, ge=2, le=12), container: dict[str, object] = Depends(build_container)) -> list[SkillTrendDTO]:
    use_case = container["detect_emerging_skills"]
    return use_case.execute(periods=periods)


@router.get("/declining", response_model=list[SkillTrendDTO])
def declining_skills(container: dict[str, object] = Depends(build_container)) -> list[SkillTrendDTO]:
    analyzer = container["analyze_trends"]
    return [item for item in analyzer.execute() if item.growth_rate < 0]


@router.get("/export")
def export_report(format: str = Query(pattern="^(csv|json)$")) -> dict[str, str]:
    return {"message": f"Export requested in {format}"}
