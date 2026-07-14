"""
Simulation Database Operations Repository.
"""

from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.simulation import Simulation
from app.repositories.base import BaseRepository


class SimulationRepository(BaseRepository[Simulation]):
    """Repository managing query selections on the Simulation model."""

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(Simulation, session)

    async def get_by_user_id(
        self, user_id: UUID, offset: int = 0, limit: int = 20
    ) -> Sequence[Simulation]:
        """Fetch list of user simulations with pagination limits."""
        query = (
            select(Simulation)
            .where(Simulation.user_id == user_id)
            .order_by(Simulation.created_at.desc())
            .offset(offset)
            .limit(limit)
        )
        result = await self.session.execute(query)
        return result.scalars().all()

    async def count_by_user_id(self, user_id: UUID) -> int:
        """Count total simulation entries completed by user."""
        query = (
            select(func.count())
            .select_from(Simulation)
            .where(Simulation.user_id == user_id)
        )
        result = await self.session.execute(query)
        return result.scalar_one()
