"""
Generic Database Repository Pattern.

Abstracts basic CRUD queries away from endpoints and service layers.
"""

from collections.abc import Sequence
from typing import Generic, TypeVar
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.base import Base

ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository(Generic[ModelType]):
    """Generic base repository for common database CRUD operations."""

    def __init__(self, model: type[ModelType], session: AsyncSession) -> None:
        self.model = model
        self.session = session

    async def get_by_id(self, id: UUID) -> ModelType | None:
        """Fetch a single record by primary key UUID."""
        return await self.session.get(self.model, id)

    async def list_all(self) -> Sequence[ModelType]:
        """Fetch all records of this model type."""
        result = await self.session.execute(select(self.model))
        return result.scalars().all()

    async def create(self, instance: ModelType) -> ModelType:
        """Add a new model instance to the session."""
        self.session.add(instance)
        await self.session.flush()
        await self.session.refresh(instance)
        return instance

    async def delete(self, instance: ModelType) -> None:
        """Remove a record from the database session."""
        await self.session.delete(instance)
        await self.session.flush()
