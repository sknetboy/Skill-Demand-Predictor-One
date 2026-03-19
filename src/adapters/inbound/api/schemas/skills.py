from uuid import UUID

from pydantic import BaseModel

from src.domain.value_objects.skill_category import SkillCategory
from src.domain.value_objects.trend_signal import TrendSignal


class SkillResponse(BaseModel):
    id: UUID
    name: str
    canonical_name: str
    category: SkillCategory
    aliases: list[str]
    frequency_by_period: dict[str, int]
    trend_signal: TrendSignal | None = None
