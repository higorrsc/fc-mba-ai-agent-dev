"""Ticket Resolution"""

from google.adk.workflow import START, Workflow

from agents.ticket.resolution.agents.attendant.agent import attendant_agent

from .nodes import finish_ticket_node, refuse_ticket_node, triage_ticket_node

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
            },
        ),
        (attendant_agent, finish_ticket_node),
    ],
)
