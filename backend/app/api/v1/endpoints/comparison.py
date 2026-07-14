"""
Comparison cost matrix endpoints.
"""

import uuid
import math
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api.dependencies import get_db, get_current_user
from app.models.user import User
from app.models.simulation import Simulation
from app.core.constants import CONTAINER_SPECS
from app.schemas.optimization import ComparisonRequest, CostComparisonResponse
from app.services.comparison.comparison_service import ComparisonService
from app.utils.response import wrap_success

router = APIRouter(prefix="/comparison", tags=["Comparison"])


@router.post(
    "",
    summary="Compute side-by-side current vs AI cost-benefit matrices",
)
async def compare_scenarios(
    payload: ComparisonRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Compute financial layout metrics comparison."""
    # Query simulation with its loaded optimization results
    result = await db.execute(
        select(Simulation).where(
            Simulation.id == payload.simulation_id,
            Simulation.user_id == current_user.id
        )
    )
    simulation = result.scalar_one_or_none()
    if not simulation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Simulation {payload.simulation_id} not found",
        )

    # Find the recommended optimization result
    recommended_res = next(
        (res for res in simulation.optimization_results if res.is_recommended),
        simulation.optimization_results[0] if simulation.optimization_results else None
    )

    if not recommended_res:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No optimization results found for this simulation",
        )

    # Calculate optimized carton and pallet costs dynamically
    total_cartons = math.ceil(simulation.shipment_quantity / recommended_res.units_per_carton)
    if recommended_res.carton_weight_kg < 8.0:
        board_grade_cost = 0.50
    elif recommended_res.carton_weight_kg < 18.0:
        board_grade_cost = 0.85
    else:
        board_grade_cost = 1.25
        
    optimized_carton_cost = total_cartons * board_grade_cost
    total_pallets = math.ceil(total_cartons / recommended_res.cartons_per_pallet)
    optimized_pallet_cost = total_pallets * 25.0

    # Retrieve freight rate for baseline calculations
    freight_spec = CONTAINER_SPECS.get(recommended_res.container_type, {"freight_rate": 4500.0})
    freight_rate = freight_spec["freight_rate"]

    comp_service = ComparisonService()

    # Generate baseline (current loose loading scenario)
    baseline = await comp_service.generate_baseline_scenario(
        shipment_quantity=simulation.shipment_quantity,
        package_cost=recommended_res.packaging_cost / simulation.shipment_quantity,
        carton_cost=optimized_carton_cost / max(1, total_cartons),
        pallet_cost=25.0,
        freight_rate=freight_rate
    )

    # Map fields to CostBreakdown schema structure
    current = {
        "package_dimensions": "Loose loading",
        "carton_dimensions": "Loose loading",
        "packaging_cost": baseline["packaging_cost"],
        "carton_cost": baseline["carton_cost"],
        "pallet_cost": baseline["pallet_cost"],
        "freight_cost": baseline["freight_cost"],
        "material_cost": baseline["material_cost"],
        "total_cost": baseline["total_cost"],
        "container_utilization": baseline["container_utilization"],
        "containers_needed": baseline["containers_needed"],
    }

    optimized = {
        "package_dimensions": f"{recommended_res.package_length:.0f}x{recommended_res.package_width:.0f}x{recommended_res.package_height:.0f} mm",
        "carton_dimensions": f"{recommended_res.carton_length:.0f}x{recommended_res.carton_width:.0f}x{recommended_res.carton_height:.0f} mm",
        "packaging_cost": recommended_res.packaging_cost,
        "carton_cost": optimized_carton_cost,
        "pallet_cost": optimized_pallet_cost,
        "freight_cost": recommended_res.freight_cost,
        "material_cost": recommended_res.packaging_cost * 0.70, # Material constitutes portion
        "total_cost": recommended_res.total_cost,
        "container_utilization": recommended_res.container_utilization,
        "containers_needed": recommended_res.containers_needed,
    }

    comparison = await comp_service.compare_scenarios(current, optimized)
    comparison["simulation_id"] = payload.simulation_id

    return wrap_success(
        data=comparison,
        message="Scenario comparison completed successfully"
    )
