from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from app.config import settings

# Every ORM model (repositories, files, chunks, ...) will inherit from this.
class Base(DeclarativeBase):
    pass


engine = create_async_engine(
    settings.database_url,
    echo=(settings.environment == "development"),
    connect_args={"ssl": "require"},  # Neon requires SSL; asyncpg wants it here, not in the URL
)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def get_db():
    """FastAPI dependency: yields a DB session, closes it when the request ends."""
    async with AsyncSessionLocal() as session:
        yield session
