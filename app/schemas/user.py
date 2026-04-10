from pydantic import BaseModel, EmailStr, Field, PositiveInt
from typing import Optional


class UserCreate(BaseModel):
    name:str = Field(..., min_length=3, max_length=15)
    email: EmailStr = Field(..., examples=["user@example.com"])
    password: str = Field(..., min_length=8, max_length=20)

class UserResponse(BaseModel):
    id: PositiveInt
    name: str
    email:str
    
    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=15)
    email: Optional[EmailStr] = Field(None, examples=["user@example.co"])
    password: Optional[str] = Field(None, min_length=8, max_length=20)

class Token(BaseModel):
    access_token:str
    token_type : str #allways Bearer
