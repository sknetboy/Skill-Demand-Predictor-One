from uuid import UUID

from pydantic import BaseModel

from src.domain.value_objects.skill_category import SkillCategory
from src.domain.value_objects.trend_signal import TrendSignal


class SkillTrendDTO(BaseModel):
    """DTO used by reports and API responses for skill trends."""

    skill_id: UUID
    name: str
    canonical_name: str
    category: SkillCategory
    frequency_by_period: dict[str, int]
    trend_signal: TrendSignal | None = None
    growth_rate: float = 0.0
