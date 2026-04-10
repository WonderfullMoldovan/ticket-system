from pydantic import BaseModel, Field, PositiveInt
from typing import Optional

class TeamCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=15)
    user_ids: Optional[list[PositiveInt]] = Field(default_factory=list)
    created_by: PositiveInt

class TeamResponse(BaseModel):
    id: PositiveInt
    name: str
    user_ids: list[PositiveInt] = Field(default_factory=list)
    created_by: PositiveInt

    class Config:
        from_attributes = True

class TeamUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=15)
    user_ids: Optional[list[PositiveInt]] = Field(default_factory=list)

class TeamAddUsers(BaseModel):
    user_ids:list[int]
