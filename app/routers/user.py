from fastapi import APIRouter, Depends, HTTPException
from app.dependencies import get_current_user, get_user_service
from app.models.user import User
from app.schemas.user import UserResponse, UserUpdate
from app.services.user import UserService


router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.get("/me", response_model=UserResponse)
async def get_user_me(current_user: User = Depends(get_current_user)):
    return current_user

@router.delete("/me")
async def delete_user(current_user: User = Depends(get_current_user), service: UserService = Depends(get_user_service)):
    await service.delete_user(current_user.id)
    return {"detail": "User deleted successfully"}

@router.put("/me", response_model=UserResponse)
async def update_user(data: UserUpdate, current_user: User = Depends(get_current_user), service: UserService = Depends(get_user_service)):
    return await service.update_user(current_user.id, data)
