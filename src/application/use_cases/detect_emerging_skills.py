from src.application.dtos.skill_trend_dto import SkillTrendDTO
from src.domain.ports.inbound.i_get_trend_report import IGetTrendReport
from src.domain.ports.outbound.i_skill_repository import ISkillRepository
from src.domain.value_objects.trend_signal import TrendSignal


class DetectEmergingSkills(IGetTrendReport):
    """Return skills whose recent demand indicates emergence."""

    def __init__(self, skill_repo: ISkillRepository) -> None:
        self.skill_repo = skill_repo

    def execute(self, periods: int = 4) -> list[SkillTrendDTO]:
        skills = self.skill_repo.list(limit=500, offset=0)
        result: list[SkillTrendDTO] = []
        for skill in skills:
            if len(skill.frequency_by_period) >= periods and skill.is_emerging():
                result.append(
                    SkillTrendDTO(
                        skill_id=skill.id,
                        name=skill.name,
                        canonical_name=skill.canonical_name,
                        category=skill.category,
                        frequency_by_period=skill.frequency_by_period,
                        trend_signal=TrendSignal.EMERGING,
                        growth_rate=0.0,
                    )
                )
        return result
