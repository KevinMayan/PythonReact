from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncEngine, AsyncSession 
from sqlalchemy.orm import DeclarativeBase
from src.core.config import settings

class Base(DeclarativeBase):
    pass

engine : AsyncEngine = create_async_engine(
        settings.DATABASE_URL,
        pool_pre_ping=settings.POOL_PRE_PING,
        pool_size=settings.POOL_SIZE,
        max_overflow=settings.MAX_OVERFLOW,
)

SessionLocal : AsyncSession = async_sessionmaker(
        bind=engine,
        autoflush=settings.AUTOFLUSH,
        autocommit=settings.AUTOCOMMIT,
        expire_on_commit=settings.EXPIRE_ON_COMMIT,
)
