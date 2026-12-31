"""Statuses"""

from enum import StrEnum


class TicketStatus(StrEnum):
    """Represents ticket statuses"""

    PENDING = "pending"
    AWAITING_APPROVAL = "awaiting_approval"
    RESOLVED = "resolved"
    ESCALATED = "escalated"
    FAILED = "failed"
    AUTO_CLOSED = "auto_closed"
