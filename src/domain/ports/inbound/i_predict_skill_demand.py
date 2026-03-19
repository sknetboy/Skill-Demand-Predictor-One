from abc import ABC, abstractmethod

from src.application.dtos.prediction_dto import PredictionDTO, PredictionRequestDTO


class IPredictSkillDemand(ABC):
    """Inbound port for running future-demand forecasts for skills."""

    @abstractmethod
    def execute(self, request: PredictionRequestDTO) -> list[PredictionDTO]:
        raise NotImplementedError
