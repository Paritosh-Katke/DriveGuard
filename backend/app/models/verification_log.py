from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class VerificationLog(Base):

    __tablename__ = "verification_logs"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    driver_profile_id: Mapped[int | None] = mapped_column(
        ForeignKey("driver_profiles.id"),
        nullable=True
    )

    verification_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    provider: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    verification_reference: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    verification_status: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    remarks: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )