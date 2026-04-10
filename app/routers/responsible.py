from app.dependencies import get_current_user, get_responsible_service, get_ticket_service
from app.services.responsible import ResponsibleService
from app.models.user import User
from app.schemas.responsible import ResponsibleResponse, ResponsibleCreate
from fastapi import APIRouter, Depends



router = APIRouter(prefix="/responsibles", tags=["responsibles"])

@router.post("/", response_model=ResponsibleResponse)
async def create_responsible(data:ResponsibleCreate, service: ResponsibleService = Depends(get_responsible_service),current_user: User = Depends(get_current_user)):
    """Create a new responsible for a ticket"""
    return await service.asign_responsible(data.ticket_id, current_user.id, data.user_id, data.team_id)

@router.get("/{responsible_id}", response_model=ResponsibleResponse)
async def get_responsible(responsible_id: int, service: ResponsibleService = Depends(get_responsible_service), current_user: User = Depends(get_current_user)):
    """Get a responsible by ID"""
    return await service.get_responsible(responsible_id, current_user.id)
@router.delete("/{responsible_id}")
async def delete_responsible(responsible_id: int, service: ResponsibleService = Depends(get_responsible_service), current_user:User = Depends(get_current_user)):
    """Delete a responsible by ID"""
    await service.delete_responsible(responsible_id, current_user.id)
    return {"detail": "Responsible deleted successfully"}
