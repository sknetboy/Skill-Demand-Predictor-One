from dataclasses import dataclass, field
from datetime import date
from uuid import UUID


@dataclass(slots=True)
class JobPosting:
    """Business entity representing a job ad ingested from an external source."""

    id: UUID
    title: str
    description: str
    industry: str
    country: str
    posted_at: date
    skills_raw: list[str] = field(default_factory=list)
