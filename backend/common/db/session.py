from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from backend.common.config import settings
from typing import AsyncGenerator

async_engine = create_async_engine(
    url=settings.DB_URL,
    echo=settings.DEBUG,
)

async_session_maker = async_sessionmaker(async_engine, expire_on_commit=False)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session
