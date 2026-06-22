from sqlalchemy.ext.asyncio import AsyncSession
from src.db.database import SessionLocal

async def get_db() -> AsyncSession | None:
    async with SessionLocal() as db:
        try:
            yield db
        except Exception:
            await db.rollback()
            raise
