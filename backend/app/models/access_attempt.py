from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class AccessAttempt(Base):

    __tablename__ = "access_attempts"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    vehicle_id: Mapped[int] = mapped_column(
        ForeignKey("vehicles.id"),
        nullable=False
    )

    driver_user_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True
    )

    attempt_status: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    denial_reason: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    authentication_method: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    device_identifier: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    attempted_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )