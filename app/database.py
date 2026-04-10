from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from app.config import settings

# Async engine
engine = create_async_engine(settings.database_url)
# Async session
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)
# Base class for all models
class Base(DeclarativeBase):
    """Base class for all models"""
    pass

async def get_async_session():
    """Get a database session"""
    async with AsyncSessionLocal() as session:
        yield session

async def init_db():
    """Initialize the database"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)