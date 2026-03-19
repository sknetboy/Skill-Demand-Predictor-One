from collections import defaultdict

from src.application.dtos.skill_trend_dto import SkillTrendDTO
from src.domain.ports.outbound.i_skill_repository import ISkillRepository
from src.domain.value_objects.trend_signal import TrendSignal


class AnalyzeTrends:
    """Aggregate stored skill histories into trend DTOs."""

    def __init__(self, skill_repo: ISkillRepository) -> None:
        self.skill_repo = skill_repo

    def execute(self, limit: int = 100, offset: int = 0) -> list[SkillTrendDTO]:
        skills = self.skill_repo.list(limit=limit, offset=offset)
        result: list[SkillTrendDTO] = []
        for skill in skills:
            periods = sorted(skill.frequency_by_period)
            growth = 0.0
            if len(periods) >= 2:
                growth = skill.growth_rate(periods[-2], periods[-1])
            signal = TrendSignal.EMERGING if skill.is_emerging() else skill.trend_signal or TrendSignal.STABLE
            result.append(
                SkillTrendDTO(
                    skill_id=skill.id,
                    name=skill.name,
                    canonical_name=skill.canonical_name,
                    category=skill.category,
                    frequency_by_period=defaultdict(int, skill.frequency_by_period),
                    trend_signal=signal,
                    growth_rate=growth,
                )
            )
        return result
