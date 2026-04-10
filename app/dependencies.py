from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status
from jose import JWTError, jwt
from sqlalchemy import select
from datetime import datetime, timedelta, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from app.config import settings
from app.database import get_async_session
from app.models.user import User
from app.services.comment import CommentService
from app.services.responsible import ResponsibleService
from app.services.team import TeamService
from app.services.ticket import TicketService
from app.services.user import UserService
# OAuth2 authentication
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_user_service(db: AsyncSession = Depends(get_async_session)):
    return UserService(db)
def get_ticket_service(db: AsyncSession = Depends(get_async_session)):
    return TicketService(db)
def get_team_service(db: AsyncSession = Depends(get_async_session)):
    return TeamService(db)
def get_responsible_service(db: AsyncSession = Depends(get_async_session)):
    return ResponsibleService(db)
def get_comment_service(db: AsyncSession = Depends(get_async_session)):
    return CommentService(db)



def create_access_token(data: dict) -> str:
    """Create an access token"""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.token_expiration_minutes)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.secret_key.get_secret_value(), algorithm=settings.algorithm)

def decode_token(token: str) -> dict:
    """Decode a token"""
    try:
        payload = jwt.decode(token, settings.secret_key.get_secret_value(), algorithms=[settings.algorithm])
        return payload
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials")
    
async def get_current_user(token: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_async_session)):
    #Create a credentials exception
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    """Get the current user"""
    try:
        payload = decode_token(token)
        user_id = payload.get("sub")
        if user_id is None:
            raise credentials_exception
        user_id = int(user_id)
    except (JWTError, TypeError, ValueError):
        raise credentials_exception
    
    user = await db.execute(select(User).where(User.id == user_id))
    user = user.scalar_one_or_none()
    if user is None:
        raise credentials_exception
    return user
    
