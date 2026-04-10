from app.models.comment import Comment
from fastapi import HTTPException
from sqlalchemy import or_, select

from app.models.ticket import Ticket
from app.models.responsible import Responsible
from app.models.user_team import UserTeam


class CommentService:
    
    def __init__(self, db_session):
        self.db_session = db_session
    
    async def create_comment(self, content: str, current_user_id: int, ticket_id: int):
        """
        Create a new comment for a ticket
        Check if the ticket exists and the user has access to it (is responsible or is in a team that is responsible)
        """
        result = await self.db_session.execute(select(Ticket).outerjoin(Responsible, Responsible.ticket_id == Ticket.id)
                                                .outerjoin(UserTeam, UserTeam.team_id == Responsible.team_id)
                                                .where(Ticket.id == ticket_id,
                                                or_(
                                                    Responsible.user_id == current_user_id,
                                                    UserTeam.user_id == current_user_id,
                                                    UserTeam.user_id == current_user_id
                                                    )).distinct())
        ticket = result.scalar_one_or_none()
        #check if the ticket exists and the user has access to it
        if not ticket:
            raise HTTPException(status_code=404, detail="Ticket not found or you don't have access to it")
        #create the comment
        comment = Comment(content=content, user_id=current_user_id, ticket_id=ticket_id)
        self.db_session.add(comment)
        await self.db_session.commit()
        await self.db_session.refresh(comment)
        return comment

    
    async def delete_comment(self, comment_id: int, current_user_id: int):
        """Delete a comment"""
        result = await self.db_session.execute(select(Comment).where(Comment.id == comment_id))
        
        comment = result.scalar_one_or_none()
        if comment.user_id != current_user_id:
            raise HTTPException(status_code=403, detail="You don't have permission to delete this comment")
        if not comment:
            raise HTTPException(status_code=404, detail="Comment not found")
        await self.db_session.delete(comment)
        await self.db_session.commit()
    async def update_comment(self, comment_id: int, comment: str, current_user_id: int):
        """Update a comment"""
        result = await self.db_session.execute(select(Comment).where(Comment.id == comment_id))
        comment_obj = result.scalar_one_or_none()
        if comment_obj.user_id != current_user_id:
            raise HTTPException(status_code=403, detail="You don't have permission to update this comment") 
        if not comment_obj:
            raise HTTPException(status_code=404, detail="Comment not found")
        comment_obj.comment = comment
        await self.db_session.commit()
        await self.db_session.refresh(comment_obj)
        return comment_obj