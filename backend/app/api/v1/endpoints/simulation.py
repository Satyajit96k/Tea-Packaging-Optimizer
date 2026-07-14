"""
Simulation CRUD endpoints.
"""

import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import get_db, get_current_user
from app.models.simulation import Simulation
from app.models.user import User
from app.repositories.simulation_repository import SimulationRepository
from app.schemas.simulation import (
    SimulationCreate,
    SimulationResponse,
)
from app.services.simulation.simulation_service import SimulationService
from app.utils.response import wrap_success

router = APIRouter(prefix="/simulations", tags=["Simulations"])


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    summary="Create a new packaging simulation run",
)
async def create_simulation(
    payload: SimulationCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Create a new simulation and trigger the multi-stage optimization pipeline."""
    simulation = Simulation(
        user_id=current_user.id,
        tea_density=payload.tea_density,
        package_weight=payload.package_weight,
        shipment_quantity=payload.shipment_quantity,
        package_shape=payload.package_shape.value,
        packaging_material=payload.packaging_material.value,
    )
    sim_repo = SimulationRepository(db)
    await sim_repo.create(simulation)

    # Invoke SimulationService pipeline orchestrator
    service = SimulationService()
    await service.run(simulation, db)

    response_data = SimulationResponse.model_validate(simulation).model_dump()
    return wrap_success(
        data=response_data,
        message="Simulation created successfully",
        status_code=status.HTTP_201_CREATED,
    )


@router.get(
    "",
    summary="Fetch all simulation histories completed by the user",
)
async def list_simulations(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Retrieve paginated list of simulations matching active owner."""
    sim_repo = SimulationRepository(db)
    offset = (page - 1) * page_size
    
    total = await sim_repo.count_by_user_id(current_user.id)
    simulations = await sim_repo.get_by_user_id(current_user.id, offset=offset, limit=page_size)

    items = [SimulationResponse.model_validate(s).model_dump() for s in simulations]
    return wrap_success(
        data={
            "items": items,
            "total": total,
            "page": page,
            "page_size": page_size,
        },
        message="Simulations list retrieved successfully",
    )


@router.get(
    "/{simulation_id}",
    summary="Get single simulation run details",
)
async def get_simulation(
    simulation_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Fetch details of a single simulation run by ID."""
    sim_repo = SimulationRepository(db)
    simulation = await sim_repo.get_by_id(simulation_id)

    if simulation is None or simulation.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Simulation {simulation_id} not found",
        )

    response_data = SimulationResponse.model_validate(simulation).model_dump()
    return wrap_success(
        data=response_data,
        message="Simulation details retrieved successfully",
    )
