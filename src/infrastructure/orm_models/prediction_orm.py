from sqlalchemy import Float, String
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.database import Base


class PredictionORM(Base):
    __tablename__ = "predictions"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    skill_id: Mapped[str] = mapped_column(String, index=True)
    period: Mapped[str] = mapped_column(String(10), index=True)
    estimated_value: Mapped[float] = mapped_column(Float)
    lower_confidence_interval: Mapped[float] = mapped_column(Float)
    upper_confidence_interval: Mapped[float] = mapped_column(Float)
    model_name: Mapped[str] = mapped_column(String(50))
