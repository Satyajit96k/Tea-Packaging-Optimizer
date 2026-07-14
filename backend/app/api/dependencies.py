"""
FastAPI route dependency providers.

Exposes db session factories and auth validation contexts.
"""

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_current_user as core_get_current_user
from app.database.session import get_db as database_get_db
from app.models.user import User


async def get_db() -> AsyncSession:
    """Dependency injecting SQLAlchemy async session instance."""
    # We yield directly from database_get_db generator
    async for session in database_get_db():
        yield session


async def get_current_user(
    user: User = Depends(core_get_current_user),
) -> User:
    """Dependency validating active authentication credentials."""
    return user
