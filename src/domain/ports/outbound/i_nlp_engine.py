from abc import ABC, abstractmethod

from src.domain.entities.skill import Skill


class INLPEngine(ABC):
    """Outbound contract for extracting and classifying skills from raw text."""

    @abstractmethod
    def extract_skills(self, text: str) -> list[Skill]:
        raise NotImplementedError
