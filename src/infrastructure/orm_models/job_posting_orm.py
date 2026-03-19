from sqlalchemy import Date, JSON, String
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.database import Base


class JobPostingORM(Base):
    __tablename__ = "job_postings"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(String)
    industry: Mapped[str] = mapped_column(String(100), index=True)
    country: Mapped[str] = mapped_column(String(10), index=True)
    posted_at: Mapped[object] = mapped_column(Date, index=True)
    skills_raw: Mapped[list[str]] = mapped_column(JSON, default=list)
