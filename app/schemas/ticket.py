from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

from app.models.ticket import Priority, Status

class TicketCreate(BaseModel):
    name:str = Field(..., min_length=3, max_length=50)
    status:Optional[Status] = Field(default=Status.OPEN)
    priority:Optional[Priority] = Field(default=Priority.MEDIUM)
    description: Optional[str] = Field(default=None, max_length=500)
    
class TicketResponse(BaseModel):
    id: int
    name: str
    status: Status
    priority: Priority
    created_by: int
    description: Optional[str] = None
    date_created: datetime
    class Config:
        from_attributes = True

class TicketUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=3, max_length=50)
    status: Optional[Status] = None
    priority: Optional[Priority] = None
    description: Optional[str] = Field(default=None, max_length=500)