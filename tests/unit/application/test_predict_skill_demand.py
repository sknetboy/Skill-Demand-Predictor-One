from unittest.mock import Mock
from uuid import uuid4

import pytest

from src.application.dtos.prediction_dto import PredictionRequestDTO
from src.application.use_cases.predict_skill_demand import PredictSkillDemand
from src.domain.entities.skill import Skill
from src.domain.exceptions.domain_exceptions import InsufficientDataError
from src.domain.value_objects.skill_category import SkillCategory


class TestPredictSkillDemand:
    def test_raises_insufficient_data_when_less_than_4_periods(self) -> None:
        skill_repo = Mock()
        skill_repo.get_by_id.return_value = Skill(
            id=uuid4(),
            name="python",
            canonical_name="Python",
            category=SkillCategory.TECHNICAL,
            frequency_by_period={"2024-Q1": 10},
        )
        use_case = PredictSkillDemand(skill_repo, Mock(), Mock())

        with pytest.raises(InsufficientDataError):
            use_case.execute(PredictionRequestDTO(skill_id=uuid4(), horizon_periods=4))
