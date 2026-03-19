from uuid import UUID

from sqlalchemy.orm import Session

from src.domain.entities.job_posting import JobPosting
from src.domain.ports.outbound.i_job_posting_repository import IJobPostingRepository
from src.infrastructure.orm_models.job_posting_orm import JobPostingORM


class PostgresJobPostingRepository(IJobPostingRepository):
    """SQLAlchemy-backed repository for job postings."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def save_batch(self, postings: list[JobPosting]) -> None:
        for posting in postings:
            self.session.merge(
                JobPostingORM(
                    id=str(posting.id),
                    title=posting.title,
                    description=posting.description,
                    industry=posting.industry,
                    country=posting.country,
                    posted_at=posting.posted_at,
                    skills_raw=posting.skills_raw,
                )
            )
        self.session.commit()

    def list(self, limit: int = 100, offset: int = 0) -> list[JobPosting]:
        rows = self.session.query(JobPostingORM).offset(offset).limit(limit).all()
        return [
            JobPosting(
                id=UUID(row.id),
                title=row.title,
                description=row.description,
                industry=row.industry,
                country=row.country,
                posted_at=row.posted_at,
                skills_raw=row.skills_raw,
            )
            for row in rows
        ]

    def get_by_id(self, posting_id: UUID) -> JobPosting | None:
        row = self.session.get(JobPostingORM, str(posting_id))
        if row is None:
            return None
        return JobPosting(
            id=UUID(row.id),
            title=row.title,
            description=row.description,
            industry=row.industry,
            country=row.country,
            posted_at=row.posted_at,
            skills_raw=row.skills_raw,
        )
