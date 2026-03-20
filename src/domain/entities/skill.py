from dataclasses import dataclass, field
from uuid import UUID

from src.domain.value_objects.skill_category import SkillCategory
from src.domain.value_objects.trend_signal import TrendSignal


@dataclass(slots=True)
class Skill:
    """Business entity representing a normalized workforce skill and its demand history."""

    id: UUID
    name: str
    canonical_name: str
    category: SkillCategory
    aliases: list[str] = field(default_factory=list)
    frequency_by_period: dict[str, int] = field(default_factory=dict)
    trend_signal: TrendSignal | None = None

    def growth_rate(self, from_period: str, to_period: str) -> float:
        """Calculate relative growth rate between two periods."""
        start = self.frequency_by_period.get(from_period, 0)
        end = self.frequency_by_period.get(to_period, 0)
        if start == 0:
            return 1.0 if end > 0 else 0.0
        return (end - start) / start

    def is_emerging(self, threshold: float = 0.30) -> bool:
        """Determines if the skill is currently trending upwards."""
        if self.trend_signal == TrendSignal.EMERGING:
            return True
            
        periods = sorted(self.frequency_by_period)
        if len(periods) < 4:
            return False
        last_periods = periods[-4:]
        growth_values = [
            self.growth_rate(last_periods[index], last_periods[index + 1])
            for index in range(len(last_periods) - 1)
        ]
        avg_growth = sum(growth_values) / len(growth_values)
        return avg_growth > threshold
