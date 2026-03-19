from uuid import UUID

from sqlalchemy.orm import Session

from src.domain.entities.skill import Skill
from src.domain.exceptions.domain_exceptions import SkillNotFoundError
from src.domain.ports.outbound.i_skill_repository import ISkillRepository
from src.domain.value_objects.skill_category import SkillCategory
from src.domain.value_objects.trend_signal import TrendSignal
from src.infrastructure.orm_models.skill_orm import SkillORM


class PostgresSkillRepository(ISkillRepository):
    """SQLAlchemy-backed repository for normalized skills."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def save_batch(self, skills: list[Skill]) -> None:
        for skill in skills:
            self.session.merge(
                SkillORM(
                    id=str(skill.id),
                    name=skill.name,
                    canonical_name=skill.canonical_name,
                    category=skill.category.value,
                    aliases=skill.aliases,
                    frequency_by_period=skill.frequency_by_period,
                    trend_signal=skill.trend_signal.value if skill.trend_signal else None,
                )
            )
        self.session.commit()

    def list(self, filters: dict[str, str] | None = None, limit: int = 100, offset: int = 0) -> list[Skill]:
        query = self.session.query(SkillORM)
        if filters:
            if category := filters.get("category"):
                query = query.filter(SkillORM.category == category)
        rows = query.offset(offset).limit(limit).all()
        return [self._to_entity(row) for row in rows]

    def get_by_id(self, skill_id: UUID) -> Skill:
        row = self.session.get(SkillORM, str(skill_id))
        if row is None:
            raise SkillNotFoundError(f"Skill {skill_id} not found")
        return self._to_entity(row)

    def _to_entity(self, row: SkillORM) -> Skill:
        return Skill(
            id=UUID(row.id),
            name=row.name,
            canonical_name=row.canonical_name,
            category=SkillCategory(row.category),
            aliases=row.aliases or [],
            frequency_by_period=row.frequency_by_period or {},
            trend_signal=TrendSignal(row.trend_signal) if row.trend_signal else None,
        )
