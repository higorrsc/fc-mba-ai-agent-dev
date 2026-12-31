"""Ticket Resolution"""

from google.adk.workflow import START, Workflow

from agents.ticket.resolution.agents.attendant.agent import attendant_agent
from agents.ticket.resolution.agents.refunds_investigator.agent import (
    refund_investigator_agent,
)

from .nodes import (
    auto_refund_node,
    finish_ticket_node,
    refuse_ticket_node,
    triage_refund_node,
    triage_ticket_node,
)

root_agent = Workflow(
    name="resolution",
    description="Workflow de resolução de tickets",
    edges=[
        (
            START,
            triage_ticket_node,
            {
                "refuse": refuse_ticket_node,
                "attendant": attendant_agent,
                "refund_investigator": refund_investigator_agent,
            },
        ),
        (attendant_agent, finish_ticket_node),
        (
            refund_investigator_agent,
            triage_refund_node,
            {"auto_refund": auto_refund_node},
        ),
    ],
)
