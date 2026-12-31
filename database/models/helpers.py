"""Helper functions"""

from datetime import UTC, datetime
from uuid import uuid4


def _utcnow() -> datetime:
    return datetime.now(UTC)


def _new_ticket_id() -> str:
    return f"TCK-{uuid4().hex[:8].upper()}"
