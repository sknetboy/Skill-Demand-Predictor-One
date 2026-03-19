from abc import ABC, abstractmethod

from src.application.dtos.skill_trend_dto import SkillTrendDTO


class IGetTrendReport(ABC):
    """Inbound port for retrieving computed trend reports."""

    @abstractmethod
    def execute(self, periods: int = 4) -> list[SkillTrendDTO]:
        raise NotImplementedError
