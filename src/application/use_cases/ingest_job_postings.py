from src.application.dtos.job_posting_dto import JobPostingDTO
from src.domain.entities.job_posting import JobPosting
from src.domain.ports.outbound.i_job_posting_repository import IJobPostingRepository


class IngestJobPostings:
    """Validate, map and persist job postings."""

    def __init__(self, posting_repo: IJobPostingRepository) -> None:
        self.posting_repo = posting_repo

    def execute(self, request: list[JobPostingDTO]) -> int:
        postings = [JobPosting(**item.model_dump()) for item in request]
        self.posting_repo.save_batch(postings)
        return len(postings)
