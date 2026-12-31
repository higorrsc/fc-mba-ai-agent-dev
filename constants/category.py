"""Categories"""

from enum import StrEnum


class TicketCategory(StrEnum):
    """Represents ticket categories"""

    BILLING = "billing"
    BUG = "bug"
    FEATURE_REQUEST = "feature_request"
    ONBOARDING = "onboarding"
    COMPOSITE = "composite"
    UNDEFINED = "undefined"
    OUT_OF_SCOPE = "out_of_scope"
    SECURITY_INCIDENT = "security_incident"
    RESOLVED = "resolved"
