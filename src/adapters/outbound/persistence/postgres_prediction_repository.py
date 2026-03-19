from uuid import UUID

from sqlalchemy import desc
from sqlalchemy.orm import Session

from src.domain.entities.prediction import Prediction
from src.domain.ports.outbound.i_prediction_repository import IPredictionRepository
from src.infrastructure.orm_models.prediction_orm import PredictionORM


class PostgresPredictionRepository(IPredictionRepository):
    """SQLAlchemy-backed repository for forecast results."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def save_batch(self, predictions: list[Prediction]) -> None:
        for prediction in predictions:
            self.session.add(
                PredictionORM(
                    skill_id=str(prediction.skill_id),
                    period=prediction.period,
                    estimated_value=prediction.estimated_value,
                    lower_confidence_interval=prediction.lower_confidence_interval,
                    upper_confidence_interval=prediction.upper_confidence_interval,
                    model_name=prediction.model_name,
                )
            )
        self.session.commit()

    def get_latest_for_skill(self, skill_id: UUID) -> list[Prediction]:
        rows = (
            self.session.query(PredictionORM)
            .filter(PredictionORM.skill_id == str(skill_id))
            .order_by(desc(PredictionORM.period))
            .all()
        )
        return [
            Prediction(
                skill_id=UUID(row.skill_id),
                period=row.period,
                estimated_value=row.estimated_value,
                lower_confidence_interval=row.lower_confidence_interval,
                upper_confidence_interval=row.upper_confidence_interval,
                model_name=row.model_name,
            )
            for row in rows
        ]
