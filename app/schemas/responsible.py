from pydantic import BaseModel, Field
from typing import Optional

class ResponsibleCreate(BaseModel):
    ticket_id: int = Field(..., gt=0)
    user_id: Optional[int] = Field(default=None, gt=0)
    team_id: Optional[int] = Field(default=None, gt=0)


class ResponsibleResponse(BaseModel):
    id: int
    ticket_id: int
    user_id: Optional[int] = None
    team_id: Optional[int] = None
    

    class Config:
        from_attributes = True

class ResponsibleUpdate(BaseModel):
    user_id: Optional[int] = Field(default=None, gt=0)
    team_id: Optional[int] = Field(default=None, gt=0)
