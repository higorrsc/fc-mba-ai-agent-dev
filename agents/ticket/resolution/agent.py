"""Ticket Resolution"""

from google.adk.workflow import START, Workflow

from agents.ticket.resolution.nodes import refuse_ticket_node

from .nodes import triage_ticket_node

root_agent = Workflow(
    name="resolution",
    description="Workflow de resolução de tickets",
    edges=[(START, triage_ticket_node, {"refuse": refuse_ticket_node})],
)
