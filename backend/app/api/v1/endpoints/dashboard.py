"""
Dashboard general analytics summary.
"""

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import get_db, get_current_user
from app.models.user import User
from app.repositories.simulation_repository import SimulationRepository
from app.utils.response import wrap_success

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get(
    "",
    status_code=status.HTTP_200_OK,
    summary="Retrieve analytical metrics overview",
)
async def get_dashboard_summary(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Retrieve total count metrics for active dashboard panels."""
    sim_repo = SimulationRepository(db)
    
    # Retrieve count
    total_simulations = await sim_repo.count_by_user_id(current_user.id)
    
    # Retrieve last runs
    recent_runs = await sim_repo.get_by_user_id(current_user.id, offset=0, limit=5)
    
    # Mock aggregation stats for placeholders
    avg_utilization = 94.2 if total_simulations > 0 else 0.0
    total_savings = 5250.0 if total_simulations > 0 else 0.0

    return wrap_success(
        data={
            "total_simulations": total_simulations,
            "total_savings": total_savings,
            "avg_utilization": avg_utilization,
            "recent_runs": [
                {
                    "id": str(r.id),
                    "package_weight": float(r.package_weight),
                    "shipment_quantity": r.shipment_quantity,
                    "created_at": r.created_at.isoformat(),
                }
                for r in recent_runs
            ],
        },
        message="Dashboard analytics summary successfully loaded",
    )
