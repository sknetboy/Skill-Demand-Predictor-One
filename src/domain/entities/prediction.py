from dataclasses import dataclass
from uuid import UUID


@dataclass(slots=True)
class Prediction:
    """Business entity representing a forecast for a skill in a future period."""

    skill_id: UUID
    period: str
    estimated_value: float
    lower_confidence_interval: float
    upper_confidence_interval: float
    model_name: str
