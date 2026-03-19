from abc import ABC, abstractmethod

from src.application.dtos.job_posting_dto import JobPostingDTO
from src.domain.entities.skill import Skill


class IExtractSkills(ABC):
    """Inbound port for extracting skill entities from job postings."""

    @abstractmethod
    def execute(self, request: JobPostingDTO) -> list[Skill]:
        raise NotImplementedError
