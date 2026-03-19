from abc import ABC, abstractmethod
from uuid import UUID

from src.domain.entities.job_posting import JobPosting


class IJobPostingRepository(ABC):
    """Persistence contract for job postings."""

    @abstractmethod
    def save_batch(self, postings: list[JobPosting]) -> None:
        raise NotImplementedError

    @abstractmethod
    def list(self, limit: int = 100, offset: int = 0) -> list[JobPosting]:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, posting_id: UUID) -> JobPosting | None:
        raise NotImplementedError
