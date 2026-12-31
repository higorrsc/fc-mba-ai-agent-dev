"""Verdict decision"""

from enum import StrEnum


class VerdictDecision(StrEnum):
    """Represents ticket verdict decision"""

    REFUND = "refund"
    ESCALADE = "escalade"
