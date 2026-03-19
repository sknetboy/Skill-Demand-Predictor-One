from sqlalchemy import JSON, String
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.database import Base


class SkillORM(Base):
    __tablename__ = "skills"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    canonical_name: Mapped[str] = mapped_column(String(120))
    category: Mapped[str] = mapped_column(String(30), index=True)
    aliases: Mapped[list[str]] = mapped_column(JSON, default=list)
    frequency_by_period: Mapped[dict[str, int]] = mapped_column(JSON, default=dict)
    trend_signal: Mapped[str | None] = mapped_column(String(30), nullable=True)
