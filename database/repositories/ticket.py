"""Ticket repository"""

from database.engine import async_session
from database.models import TicketModel


async def create_ticket(model: TicketModel) -> TicketModel:
    """Create a ticket at database"""
    async with async_session.begin() as session:
        session.add(model)
        await session.flush()
        return model


async def update_ticket(model: TicketModel) -> TicketModel:
    """Update a ticket at database"""
    async with async_session.begin() as session:
        await session.merge(model)
        await session.flush()
        return model


async def get_ticket(ticket_id: str) -> TicketModel | None:
    """Get a ticket from database"""
    async with async_session.begin() as session:
        return await session.get(TicketModel, ticket_id)
