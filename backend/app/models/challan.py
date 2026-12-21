from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class Challan(Base):

    __tablename__ = "challans"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    vehicle_id: Mapped[int] = mapped_column(
        ForeignKey("vehicles.id"),
        nullable=False
    )

    challan_number: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    violation_type: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    challan_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    amount: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    payment_status: Mapped[str] = mapped_column(
        String(30),
        default="unpaid",
        nullable=False
    )

    severity: Mapped[str] = mapped_column(
        String(30),
        default="ordinary",
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )