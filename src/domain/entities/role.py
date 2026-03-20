from dataclasses import dataclass, field
from uuid import UUID


@dataclass(slots=True)
class Role:
    """Business entity representing a corporate job role."""

    id: UUID
    name: str
    department: str
    required_skills: list[UUID] = field(default_factory=list)
    description: str | None = None
