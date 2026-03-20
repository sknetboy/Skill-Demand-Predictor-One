from sqlalchemy import Column, ForeignKey, Integer, String, Table
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.infrastructure.database import Base

# Association tables for many-to-many relationships
role_skills = Table(
    "role_skills",
    Base.metadata,
    Column("role_id", String, ForeignKey("roles.id"), primary_key=True),
    Column("skill_id", String, ForeignKey("skills.id"), primary_key=True),
)

course_skills = Table(
    "course_skills",
    Base.metadata,
    Column("course_id", String, ForeignKey("courses.id"), primary_key=True),
    Column("skill_id", String, ForeignKey("skills.id"), primary_key=True),
)


class RoleORM(Base):
    __tablename__ = "roles"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String(120), index=True)
    department: Mapped[str] = mapped_column(String(100), index=True)
    description: Mapped[str | None] = mapped_column(String, nullable=True)

    skills = relationship("SkillORM", secondary=role_skills, backref="roles")


class CourseORM(Base):
    __tablename__ = "courses"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    title: Mapped[str] = mapped_column(String(200), index=True)
    provider: Mapped[str] = mapped_column(String(100), index=True)
    description: Mapped[str | None] = mapped_column(String, nullable=True)
    duration_hours: Mapped[int | None] = mapped_column(Integer, nullable=True)

    skills = relationship("SkillORM", secondary=course_skills, backref="courses")
