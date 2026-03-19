from abc import ABC, abstractmethod
from uuid import UUID

from src.domain.entities.prediction import Prediction


class IPredictionRepository(ABC):
    """Persistence contract for model predictions."""

    @abstractmethod
    def save_batch(self, predictions: list[Prediction]) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_latest_for_skill(self, skill_id: UUID) -> list[Prediction]:
        raise NotImplementedError
