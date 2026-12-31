"""Dev mode"""

from agents.ticket.receptionist.subagents.classifier.agent import (
    ticket_classifier_subagent,
)

root_agent = ticket_classifier_subagent.clone(update={"mode": "chat"})
