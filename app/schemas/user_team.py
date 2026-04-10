from pydantic import BaseModel, Field
from typing import Optional

class UserTeamCreate(BaseModel):
    user_id: int = Field(..., description="ID of the user", gt=0)
    team_id: int = Field(..., description="ID of the team", gt=0)

class UserTeamResponse(BaseModel):
    user_id: int
    team_id: int

    class Config:
        from_attributes = True
        