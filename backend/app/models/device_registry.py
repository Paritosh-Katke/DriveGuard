from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class DeviceRegistry(Base):

    __tablename__ = "device_registry"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    vehicle_id: Mapped[int] = mapped_column(
        ForeignKey("vehicles.id"),
        unique=True,
        nullable=False
    )

    device_identifier: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    device_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    device_status: Mapped[str] = mapped_column(
        String(30),
        default="inactive",
        nullable=False
    )

    is_authenticated: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    last_seen_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    