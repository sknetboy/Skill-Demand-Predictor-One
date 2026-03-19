from uuid import uuid4

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from src.adapters.outbound.persistence.postgres_skill_repository import PostgresSkillRepository
from src.domain.entities.skill import Skill
from src.domain.value_objects.skill_category import SkillCategory
from src.infrastructure.database import Base


def test_repository_contract_save_and_get() -> None:
    engine = create_engine("sqlite:///:memory:")
    TestingSession = sessionmaker(bind=engine)
    Base.metadata.create_all(bind=engine)
    session: Session = TestingSession()
    repo = PostgresSkillRepository(session)
    skill = Skill(
        id=uuid4(),
        name="python",
        canonical_name="Python",
        category=SkillCategory.TECHNICAL,
        frequency_by_period={"2024-Q1": 10, "2024-Q2": 12, "2024-Q3": 18, "2024-Q4": 25},
    )

    repo.save_batch([skill])
    loaded = repo.get_by_id(skill.id)

    assert loaded.name == "python"
    assert loaded.frequency_by_period["2024-Q4"] == 25
