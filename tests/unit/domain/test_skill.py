from uuid import uuid4

from src.domain.entities.skill import Skill
from src.domain.value_objects.skill_category import SkillCategory


def test_growth_rate_and_emerging_signal() -> None:
    skill = Skill(
        id=uuid4(),
        name="python",
        canonical_name="Python",
        category=SkillCategory.TECHNICAL,
        frequency_by_period={"2024-Q1": 10, "2024-Q2": 15, "2024-Q3": 20, "2024-Q4": 30},
    )

    assert skill.growth_rate("2024-Q1", "2024-Q2") == 0.5
    assert skill.is_emerging(threshold=0.2) is True
