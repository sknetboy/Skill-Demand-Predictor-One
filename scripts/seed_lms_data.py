import uuid
from sqlalchemy.orm import Session
from src.infrastructure.di_container import build_container
from src.domain.entities.role import Role
from src.domain.entities.course import Course
from src.domain.entities.skill import Skill
from src.domain.value_objects.skill_category import SkillCategory
from src.domain.value_objects.trend_signal import TrendSignal
from src.infrastructure.orm_models.skill_orm import SkillORM

def seed_lms():
    container = build_container()
    lms_repo = container["lms_repo"]
    skill_repo = container["skill_repo"]
    session: Session = container["session"]
    
    # 1. Get or create some skills
    skill_names = ["Python", "FastAPI", "AWS", "Docker"]
    skill_map = {}
    
    for name in skill_names:
        existing = session.query(SkillORM).filter(SkillORM.name == name).first()
        if existing:
            skill_map[name] = uuid.UUID(existing.id)
        else:
            new_id = uuid.uuid4()
            s = Skill(
                id=new_id, 
                name=name, 
                canonical_name=name.lower(), 
                category=SkillCategory.TECHNICAL, 
                trend_signal=TrendSignal.EMERGING if name == "FastAPI" else TrendSignal.STABLE
            )
            skill_repo.save_batch([s])
            skill_map[name] = new_id
    
    python_id = skill_map["Python"]
    fastapi_id = skill_map["FastAPI"]
    aws_id = skill_map["AWS"]
    docker_id = skill_map["Docker"]
    
    # 2. Create Roles
    backend_role = Role(
        id=uuid.uuid4(),
        name="Backend Engineer",
        department="Engineering",
        description="Responsible for server-side logic.",
        required_skills=[python_id, fastapi_id]
    )
    lms_repo.save_role(backend_role)
    
    # 3. Create Courses
    courses = [
        Course(
            id=uuid.uuid4(),
            title="Mastering FastAPI",
            provider="Internal Training",
            target_skills=[fastapi_id, python_id],
            duration_hours=20
        ),
        Course(
            id=uuid.uuid4(),
            title="Cloud Architecture with AWS",
            provider="AWS Academy",
            target_skills=[aws_id],
            duration_hours=40
        ),
        Course(
            id=uuid.uuid4(),
            title="Containerization with Docker",
            provider="Coursera",
            target_skills=[docker_id],
            duration_hours=15
        )
    ]
    
    for c in courses:
        lms_repo.save_course(c)
    
    print("LMS Seed data created successfully!")

if __name__ == "__main__":
    seed_lms()
