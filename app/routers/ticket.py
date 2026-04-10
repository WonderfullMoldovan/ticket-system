from fastapi import APIRouter, Depends
from app.dependencies import get_current_user, get_ticket_service
from app.services.ticket import TicketService
from app.schemas.ticket import TicketCreate, TicketResponse, TicketUpdate
from app.models.user import User

router = APIRouter(
    prefix="/tickets",
    tags=["tickets"]
)

@router.get("/", response_model=list[TicketResponse])
async def get_tickets(service: TicketService = Depends(get_ticket_service),current_user:User = Depends(get_current_user)):
    return await service.get_tickets(current_user.id)

@router.get("/{ticket_id}", response_model=TicketResponse)
async def get_ticket(ticket_id: int, service: TicketService = Depends(get_ticket_service), current_user:User = Depends(get_current_user)):
    ticket = await service.get_ticket(ticket_id, current_user.id)
    return ticket

@router.post("/", response_model=TicketResponse)
async def create_ticket(data: TicketCreate, service: TicketService = Depends(get_ticket_service), current_user:User = Depends(get_current_user)):
    return await service.create_ticket(data, current_user.id)

@router.delete("/{ticket_id}")
async def delete_ticket(ticket_id: int, service: TicketService = Depends(get_ticket_service), current_user:User = Depends(get_current_user)):
    await service.delete_ticket(ticket_id, current_user.id)
    return {"detail": "Ticket deleted successfully"}

@router.put("/{ticket_id}", response_model=TicketResponse)
async def update_ticket(ticket_id: int, data: TicketUpdate, service: TicketService = Depends(get_ticket_service), current_user:User = Depends(get_current_user)):
    return await service.update_ticket(data, current_user.id, ticket_id)


@router.patch("/{ticket_id}", response_model=TicketResponse)
async def patch_ticket(ticket_id: int, data: TicketUpdate, service:TicketService = Depends(get_ticket_service), current_user:User = Depends(get_current_user)):
    return await service.patch_ticket(data, current_user.id, ticket_id)