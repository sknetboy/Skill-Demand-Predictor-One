from datetime import date
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class JobPostingDTO(BaseModel):
    """Validated input/output DTO for job posting ingestion."""

    id: UUID = Field(default_factory=uuid4)
    title: str
    description: str
    industry: str
    country: str
    posted_at: date
    skills_raw: list[str] = Field(default_factory=list)
