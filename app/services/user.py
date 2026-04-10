from fastapi import HTTPException
from app.utils.security import hash_password, verify_password
from app.models.user import User
from sqlalchemy import select
from app.schemas.user import UserCreate



class UserService:
    def __init__(self, db):
        self.db = db

    async def create_user(self, data:UserCreate):
        """Create a new user"""
        result = await self.db.execute(select(User).where(User.email == data.email))
        existing_user = result.scalar_one_or_none()
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")
        hashed_password = hash_password(data.password)
        user = User(
            name=data.name,
            email=data.email,
            hashed_password=hashed_password
        )
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    
    async def delete_user(self, user_id: int):
        """Delete a user"""
        result =  await self.db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        await self.db.delete(user)
        await self.db.commit()

    async def get_user(self, user_id: int) -> User:
        """Get a user by ID"""
        
        result = await self.db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user
    
    async def update_user(self, user_id: int, data: User) -> User:
        """Update a user"""
        result = await self.db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        if data.password:
            user.hashed_password = hash_password(data.password)
        if data.name:
            user.name = data.name
        if data.email:
            user.email = data.email
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def authenticate_user(self, email:str, password:str) -> User:
        """Authenticate a user"""
        result = await self.db.execute(select(User).where(User.email == email))
        user = result.scalar_one_or_none()
        if not user:
            raise HTTPException(status_code=401, detail="Invalid creadentials")
        if not verify_password(password, user.hashed_password):
            raise HTTPException(status_code=400, detail="Incorrect email or password")
        return user
    
    async def get_user_by_email(self, email: str) -> User:
        """Get a user by email"""
        result = await self.db.execute(select(User).where(User.email == email))
        user = result.scalar_one_or_none()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user
    