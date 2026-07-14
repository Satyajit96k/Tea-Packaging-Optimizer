"""
Pydantic v2 schemas for Simulation input/output contracts.

Validates user-provided tea/shipment parameters and serializes results.
Validation only — no business logic per CodingStandards.
"""

import uuid
from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


# ---------------------------------------------------------------------------
# Enums for constrained string fields
# ---------------------------------------------------------------------------
class PackageShape(StrEnum):
    """Allowed package geometry types."""

    RECTANGULAR = "rectangular"
    CYLINDRICAL = "cylindrical"


class PackagingMaterial(StrEnum):
    """Allowed primary packaging materials."""

    FOIL_POUCH = "foil_pouch"
    CARDBOARD_BOX = "cardboard_box"
    PAPER_WRAP = "paper_wrap"
    TIN_CANISTER = "tin_canister"
    PLASTIC_CONTAINER = "plastic_container"


# ---------------------------------------------------------------------------
# Request Schemas
# ---------------------------------------------------------------------------
class SimulationCreate(BaseModel):
    """Input parameters to create a new optimization simulation."""

    tea_density: float = Field(
        ...,
        gt=0,
        le=2.0,
        description="Tea bulk density in g/cm³ (typical range 0.3–0.8)",
        examples=[0.5],
    )
    package_weight: float = Field(
        ...,
        gt=0,
        le=10_000,
        description="Individual package net weight in grams",
        examples=[250.0],
    )
    shipment_quantity: int = Field(
        ...,
        gt=0,
        le=10_000_000,
        description="Total number of packages in the shipment",
        examples=[10000],
    )
    package_shape: PackageShape = Field(
        ...,
        description="Package geometry: rectangular or cylindrical",
        examples=["rectangular"],
    )
    packaging_material: PackagingMaterial = Field(
        ...,
        description="Primary packaging material type",
        examples=["foil_pouch"],
    )


# ---------------------------------------------------------------------------
# Response Schemas
# ---------------------------------------------------------------------------
class OptimizationResultResponse(BaseModel):
    """Pydantic model for serializing optimization results."""
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    simulation_id: uuid.UUID
    package_length: float
    package_width: float
    package_height: float
    fill_ratio: float
    material_usage_cm2: float
    carton_length: float
    carton_width: float
    carton_height: float
    units_per_carton: int
    carton_weight_kg: float
    cartons_per_layer: int
    layers_per_pallet: int
    cartons_per_pallet: int
    pallet_height_mm: float
    container_type: str
    container_utilization: float
    containers_needed: int
    empty_space_cm3: float
    packaging_cost: float
    freight_cost: float
    total_cost: float
    total_savings: float
    is_recommended: bool
    created_at: datetime


class SimulationResponse(BaseModel):
    """Full simulation record returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    user_id: uuid.UUID
    tea_density: float
    package_weight: float
    shipment_quantity: int
    package_shape: str
    packaging_material: str
    created_at: datetime
    results: list[OptimizationResultResponse] = Field(
        default=[],
        validation_alias="optimization_results",
    )



class SimulationListResponse(BaseModel):
    """Paginated list of simulations."""

    items: list[SimulationResponse]
    total: int
    page: int
    page_size: int
