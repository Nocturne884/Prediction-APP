from datetime import datetime

from sqlalchemy import DateTime, Float, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class CheckInRecord(Base):
    __tablename__ = 'check_ins'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    sleep_hours: Mapped[float | None] = mapped_column(Float, nullable=True)
    sleep_range: Mapped[str | None] = mapped_column(String(20), nullable=True)
    activity_minutes: Mapped[int] = mapped_column(Integer, nullable=False)
    meals_today: Mapped[int] = mapped_column(Integer, nullable=False)
    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )