from abc import ABC, abstractmethod
from typing import Any
from uuid import UUID


class IForecastModel(ABC):
    """Contract implemented by concrete forecasting models."""

    @abstractmethod
    def predict(self, horizon: int) -> list[dict[str, Any]]:
        raise NotImplementedError


class IMLModelStore(ABC):
    """Contract for training, loading and persisting forecasting models."""

    @abstractmethod
    def train(self, skill_id: UUID, series: dict[str, int]) -> dict[str, float | str]:
        raise NotImplementedError

    @abstractmethod
    def load(self, skill_id: UUID) -> IForecastModel:
        raise NotImplementedError

    @abstractmethod
    def save_metadata(self, skill_id: UUID, metadata: dict[str, Any]) -> None:
        raise NotImplementedError
