from uuid import UUID
from sqlalchemy.orm import Session
from src.infrastructure.orm_models.lms_orm import RoleORM, CourseORM
from src.infrastructure.orm_models.skill_orm import SkillORM
from src.domain.entities.role import Role
from src.domain.entities.course import Course

class PostgresLMSRepository:
    def __init__(self, session: Session):
        self.session = session

    def save_role(self, role: Role) -> None:
        orm = RoleORM(
            id=str(role.id),
            name=role.name,
            department=role.department,
            description=role.description
        )
        if role.required_skills:
            skills = self.session.query(SkillORM).filter(SkillORM.id.in_([str(s) for s in role.required_skills])).all()
            orm.skills = skills
        
        self.session.merge(orm)
        self.session.commit()

    def list_roles(self) -> list[Role]:
        orms = self.session.query(RoleORM).all()
        return [
            Role(
                id=UUID(orm.id),
                name=orm.name,
                department=orm.department,
                description=orm.description,
                required_skills=[UUID(s.id) for s in orm.skills]
            ) for orm in orms
        ]

    def save_course(self, course: Course) -> None:
        orm = CourseORM(
            id=str(course.id),
            title=course.title,
            provider=course.provider,
            description=course.description,
            duration_hours=course.duration_hours
        )
        if course.target_skills:
            skills = self.session.query(SkillORM).filter(SkillORM.id.in_([str(s) for s in course.target_skills])).all()
            orm.skills = skills
        
        self.session.merge(orm)
        self.session.commit()

    def list_courses(self) -> list[Course]:
        orms = self.session.query(CourseORM).all()
        return [
            Course(
                id=UUID(orm.id),
                title=orm.title,
                provider=orm.provider,
                description=orm.description,
                duration_hours=orm.duration_hours,
                target_skills=[UUID(s.id) for s in orm.skills]
            ) for orm in orms
        ]
    
    def get_role_by_id(self, role_id: UUID) -> Role | None:
        orm = self.session.query(RoleORM).filter(RoleORM.id == str(role_id)).first()
        if not orm:
            return None
        return Role(
            id=UUID(orm.id),
            name=orm.name,
            department=orm.department,
            description=orm.description,
            required_skills=[UUID(s.id) for s in orm.skills]
        )
