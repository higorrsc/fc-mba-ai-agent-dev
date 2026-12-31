"""Ticket model"""

from datetime import datetime

from sqlalchemy import Boolean, DateTime, Float, String, Text
from sqlalchemy import Enum as SqlEnum
from sqlalchemy.orm import Mapped, composite, mapped_column

from constants import TicketCategory, TicketStatus
from database.engine import Base

from .helpers import _new_ticket_id, _utcnow
from .value_objects import ClassificationModel


class TicketModel(Base):
    """Tickets database table"""

    __tablename__ = "tickets"

    id: Mapped[str] = mapped_column(
        String(64),
        primary_key=True,
        default=_new_ticket_id,
    )

    customer_id: Mapped[str] = mapped_column(
        String(64),
        index=True,
    )

    message: Mapped[str] = mapped_column(
        Text,
        default="",
    )

    status: Mapped[TicketStatus] = mapped_column(
        SqlEnum(TicketStatus),
        default=TicketStatus.PENDING,
    )

    classification: Mapped[ClassificationModel] = composite(
        mapped_column(
            "cls_category",
            SqlEnum(TicketCategory),
        ),
        mapped_column("cls_confidence", Float),
        mapped_column("cls_justification", Text),
        mapped_column("cls_needs_refund", Boolean),
    )

    response: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    error: Mapped[str | None] = mapped_column(
        Text,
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
