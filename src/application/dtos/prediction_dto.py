from uuid import UUID

from pydantic import BaseModel, Field

from src.domain.entities.prediction import Prediction


class PredictionRequestDTO(BaseModel):
    """Request DTO for forecasting future demand."""

    skill_id: UUID
    horizon_periods: int = Field(ge=1, le=12)


class PredictionDTO(BaseModel):
    """DTO returned by prediction use cases and API handlers."""

    skill_id: UUID
    period: str
    estimated_value: float
    lower_confidence_interval: float
    upper_confidence_interval: float
    model_name: str

    @classmethod
    def from_model_output(cls, skill_id: UUID, payload: dict[str, float | str]) -> "PredictionDTO":
        return cls(
            skill_id=skill_id,
            period=str(payload["period"]),
            estimated_value=float(payload["estimated_value"]),
            lower_confidence_interval=float(payload["lower_confidence_interval"]),
            upper_confidence_interval=float(payload["upper_confidence_interval"]),
            model_name=str(payload["model_name"]),
        )

    def to_entity(self) -> Prediction:
        return Prediction(
            skill_id=self.skill_id,
            period=self.period,
            estimated_value=self.estimated_value,
            lower_confidence_interval=self.lower_confidence_interval,
            upper_confidence_interval=self.upper_confidence_interval,
            model_name=self.model_name,
        )
