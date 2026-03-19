from abc import ABC, abstractmethod
from uuid import UUID

from src.domain.entities.skill import Skill


class ISkillRepository(ABC):
    """Persistence contract for normalized skills and their trends."""

    @abstractmethod
    def save_batch(self, skills: list[Skill]) -> None:
        raise NotImplementedError

    @abstractmethod
    def list(self, filters: dict[str, str] | None = None, limit: int = 100, offset: int = 0) -> list[Skill]:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, skill_id: UUID) -> Skill:
        raise NotImplementedError
