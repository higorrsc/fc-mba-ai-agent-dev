"""Refunds investigator Dev Mode"""

from agents.ticket.resolution.agents.refunds_investigator.agent import (
    refund_investigator_agent,
)

root_agent = refund_investigator_agent.clone(update={"mode": "chat"})
