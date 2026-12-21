from datetime import date, datetime

from sqlalchemy import Boolean, Date, DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class DrivingLicence(Base):

    __tablename__ = "driving_licences"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    driver_profile_id: Mapped[int] = mapped_column(
        ForeignKey("driver_profiles.id"),
        nullable=False
    )

    licence_number: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    licence_category: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    issue_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    expiry_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    verification_provider: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    verification_reference: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    verification_status: Mapped[str] = mapped_column(
        String(30),
        default="pending",
        nullable=False
    )

    is_suspended: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    is_disqualified: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    verified_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    