from sqlalchemy import select

from database.engine import async_session
from database.models import TicketEscalationModel


async def create_ticket_escalation(
    ticket_escalation: TicketEscalationModel,
) -> TicketEscalationModel:
    async with async_session.begin() as session:
        session.add(ticket_escalation)
        await session.flush()
        return ticket_escalation


async def get_ticket_escalation(ticket_id: str) -> TicketEscalationModel | None:
    async with async_session.begin() as session:
        result = await session.execute(
            select(TicketEscalationModel).where(
                TicketEscalationModel.ticket_id == ticket_id
            )
        )
        return result.scalars().first()
