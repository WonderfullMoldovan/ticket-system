from fastapi import HTTPException
from sqlalchemy import select

from app.models.responsible import Responsible
from app.models.ticket import Ticket




class ResponsibleService:
    def __init__(self, db_session):
        self.db_session = db_session

    async def asign_responsible(self, ticket_id: int, current_user_id: int, user_id: int | None = None, team_id:int | None = None):
        """Create a new responsible"""
        ticket = await self.db_session.execute(select(Ticket).where(Ticket.id == ticket_id))
        ticket = ticket.scalar_one_or_none()

        if not ticket:
            raise HTTPException(status_code=404, detail="Ticket not found")
        
        if ticket.created_by != current_user_id:
            raise HTTPException(status_code=403, detail="Only the creator of the ticket can assign a responsible")
        
        if user_id and team_id:
            raise HTTPException(status_code=400, detail="A responsible can only be assigned to a user or a team, not both")
        existing = await self.db_session.execute(select(Responsible).where(Responsible.ticket_id == ticket_id))
        existing = existing.scalar_one_or_none()
        if existing:
            existing.user_id = user_id
            existing.team_id = team_id
            responsible = existing
        else:
            responsible = Responsible(
                ticket_id=ticket_id,
                user_id=user_id,
                team_id=team_id,
                
            )
            self.db_session.add(responsible)
        
        
        
        await self.db_session.commit()
        await self.db_session.refresh(responsible)
        return responsible
    
    async def delete_responsible(self, responsible_id: int, current_user_id: int):
        """Delete a responsible by ID"""
        result = await self.db_session.execute(select(Responsible).where(Responsible.id == responsible_id))
        responsible = result.scalar_one_or_none()
        if not responsible:
            raise HTTPException(status_code=404, detail="Responsible not found")
        ticket = await self.db_session.get(Ticket, responsible.ticket_id)
        if not ticket:
            raise HTTPException(status_code=404, detail="Ticket not found")
        if ticket.created_by != current_user_id:
            raise HTTPException(status_code=403, detail="Only the creator of the ticket can delete the responsible")
        await self.db_session.delete(responsible)
        await self.db_session.commit()