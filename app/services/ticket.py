from sqlalchemy import select, or_
from fastapi import HTTPException
from app.models.responsible import Responsible
from app.models.ticket import Ticket
from app.models.user_team import UserTeam
from app.schemas.ticket import TicketCreate



class TicketService:
    def __init__(self, db_session):
        self.db_session = db_session
    async def get_tickets(self,current_user_id: int):
        """Get all tickets created by a user"""
        result = await self.db_session.execute(
            select(Ticket)
            .outerjoin(Responsible, Responsible.ticket_id == Ticket.id)
            .outerjoin(UserTeam, UserTeam.team_id == Responsible.team_id)
            .where(
                (Ticket.created_by == current_user_id) |
                (Responsible.user_id == current_user_id) |
                (UserTeam.user_id == current_user_id)
            )
        )
        tickets = result.scalars().all()
        return tickets
    
    async def create_ticket(self, data: TicketCreate, created_by: int):
        """Create a new ticket"""
        ticket = Ticket (
            **data.model_dump(),
            created_by = created_by
        )
        self.db_session.add(ticket)
        await self.db_session.commit()
        await self.db_session.refresh(ticket)
        return ticket
    
    async def get_ticket(self, ticket_id: int, current_user_id: int) -> Ticket:
        """Get a ticket by ID"""
        result = await self.db_session.execute(
            select(Ticket)
            .outerjoin(Responsible, Responsible.ticket_id == ticket_id)
            .outerjoin(UserTeam, UserTeam.team_id == Responsible.team_id)
            .where(
                Ticket.id == ticket_id,
                or_(
                    Ticket.created_by == current_user_id,
                    Responsible.user_id == current_user_id,
                    UserTeam.user_id == current_user_id
                )
            )
        )
        ticket = result.scalar_one_or_none()

        return ticket

    async def delete_ticket(self, ticket_id: int, current_user_id: int):
        """Delete a ticket"""
        result = await self.db_session.execute(select(Ticket).where(Ticket.id == ticket_id))
        ticket = result.scalar_one_or_none()
        if not ticket:
            raise HTTPException(status_code=404, detail="Ticket not found")
        if ticket.created_by != current_user_id:
            raise HTTPException(status_code=403, detail="Not authorized to access this ticket")
        await self.db_session.delete(ticket)
        await self.db_session.commit()

    async def update_ticket(self,data: dict, current_user_id: int, ticket_id: int):
        """Update a ticket"""
        result = await self.db_session.execute(select(Ticket).where(Ticket.id == ticket_id))
        ticket = result.scalar_one_or_none()
        if not ticket:
            raise HTTPException(status_code=404, detail="Ticket not found")
        if ticket.created_by != current_user_id:
            raise HTTPException(status_code=403, detail="Not authorized to access this ticket")
        ticket.title = data.title
        ticket.description = data.description
        ticket.priority = data.priority
        ticket.status = data.status
        await self.db_session.commit()
        await self.db_session.refresh(ticket)
        return ticket
    
    
    async def patch_ticket(self, data: dict, current_user_id: int, ticket_id: int):
        """Patch a ticket"""
        result = await self.db_session.execute(select(Ticket).where(Ticket.id == ticket_id))
        ticket = result.scalar_one_or_none()
        if not ticket:
            raise HTTPException(status_code=404, detail="Ticket not found")
        if ticket.created_by != current_user_id:
            raise HTTPException(status_code=403, detail="Not authorized to access this ticket")
        if data.title is not None:
            ticket.title = data.title
        if data.description is not None:
            ticket.description = data.description
        if data.priority is not None:
            ticket.priority = data.priority
        if data.status is not None:
            ticket.status = data.status
        await self.db_session.commit()
        await self.db_session.refresh(ticket)
        return ticket