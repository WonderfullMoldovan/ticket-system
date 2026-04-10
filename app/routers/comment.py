from app.dependencies import get_current_user, get_comment_service
from app.services.comment import CommentService
from app.schemas.comment import CommentResponse, CommentCreate, CommentUpdate
from app.models.user import User
from fastapi import APIRouter, Depends

router = APIRouter(prefix="/comments", tags=["comments"])

@router.post("/", response_model=CommentResponse)
async def create_comment(ticket_id: int, content: str, service: CommentService = Depends(get_comment_service), current_user: User = Depends(get_current_user)):
    """Create a new comment for a ticket"""
    return await service.create_comment(content, current_user.id, ticket_id)

@router.delete("/{comment_id}")
async def delete_comment(comment_id: int, service: CommentService = Depends(get_comment_service), current_user: User = Depends(get_current_user)):
    """Delete a comment by ID"""
    await service.delete_comment(comment_id, current_user.id)
    return {"detail": "Comment deleted successfully"}

@router.patch("/{comment_id}")
async def update_comment(comment_id: int, data: CommentUpdate, service: CommentService = Depends(get_comment_service), current_user: User = Depends(get_current_user)):
    """Update a comment by ID"""
    await service.update_comment(comment_id, data.comment, current_user.id)
    return {"detail": "Comment updated successfully"}