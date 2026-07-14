"""
OptimizationResult Database Operations Repository.
"""

from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.optimization_result import OptimizationResult
from app.repositories.base import BaseRepository


class ResultRepository(BaseRepository[OptimizationResult]):
    """Repository managing query selections on the OptimizationResult model."""

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(OptimizationResult, session)

    async def get_by_simulation_id(
        self, simulation_id: UUID
    ) -> Sequence[OptimizationResult]:
        """Fetch all candidates computed for a specific simulation run."""
        query = select(OptimizationResult).where(
            OptimizationResult.simulation_id == simulation_id
        )
        result = await self.session.execute(query)
        return result.scalars().all()

    async def get_recommended_for_simulation(
        self, simulation_id: UUID
    ) -> OptimizationResult | None:
        """Fetch the winning packaging layout recommendation."""
        query = select(OptimizationResult).where(
            OptimizationResult.simulation_id == simulation_id,
            OptimizationResult.is_recommended == True,  # noqa: E712
        )
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
