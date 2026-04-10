from pydantic import BaseModel, Field



class CommentCreate(BaseModel):
    user_id: int = Field(..., description="ID of the user creating the comment",gt=0)
    ticket_id: int = Field(..., description="ID of the ticket the comment belongs to",gt=0)
    comment: str = Field(..., description="Content of the comment",max_length=1000)

class CommentResponse(BaseModel):
    id: int
    user_id: int
    ticket_id: int
    comment: str
    date_created: str

    class Config:
        from_attributes = True

class CommentUpdate(BaseModel):
    comment: str = Field(..., description="Updated content of the comment",max_length=1000)
    