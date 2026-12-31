"""Ticket escalation model"""

from datetime import datetime

from sqlalchemy import DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from database.engine import Base

from .helpers import _utcnow


class TicketEscalationModel(Base):
    """Ticket escalation database table"""

    __tablename__ = "ticket_escalations"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    ticket_id: Mapped[str | None] = mapped_column(
        String(64),
        unique=True,
    )

    title: Mapped[str] = mapped_column(String(200))

    body: Mapped[str] = mapped_column(Text)

    severity: Mapped[str] = mapped_column(
        String(16),
        default="medium",
    )

    status: Mapped[str] = mapped_column(
        String(16),
        default="open",
    )

    external_ref: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=_utcnow,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=_utcnow,
        onupdate=_utcnow,
    )
