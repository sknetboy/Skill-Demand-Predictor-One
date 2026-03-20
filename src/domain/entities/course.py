from dataclasses import dataclass, field
from uuid import UUID


@dataclass(slots=True)
class Course:
    """Business entity representing a training course in the LMS."""

    id: UUID
    title: str
    provider: str
    target_skills: list[UUID] = field(default_factory=list)
    description: str | None = None
    duration_hours: int | None = None
