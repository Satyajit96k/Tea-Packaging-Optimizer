"""
Pydantic v2 schemas for multi-stage optimization endpoints.

Each optimization stage (Package → Carton → Pallet → Container) has its own
request/response pair. The CostComparisonResponse provides the "Current vs AI"
financial matrix.

Validation only — no business logic per CodingStandards.
"""

import uuid

from pydantic import BaseModel, ConfigDict, Field


# =============================================================================
# Stage 1: Package Optimization
# =============================================================================
class PackageOptimizationRequest(BaseModel):
    """Input for package dimension optimization."""

    simulation_id: uuid.UUID
    tea_density: float = Field(..., gt=0, description="g/cm³")
    package_weight: float = Field(..., gt=0, description="grams")
    package_shape: str = Field(..., description="rectangular | cylindrical")
    packaging_material: str


class PackageDimensions(BaseModel):
    """A single candidate package configuration."""

    length_mm: float
    width_mm: float
    height_mm: float
    volume_cm3: float
    fill_ratio_pct: float = Field(..., ge=0, le=100)
    surface_area_cm2: float
    material_cost: float


class PackageOptimizationResponse(BaseModel):
    """Package optimization results — multiple candidates per Rule 8."""

    model_config = ConfigDict(from_attributes=True)

    simulation_id: uuid.UUID
    product_volume_cm3: float
    candidates: list[PackageDimensions]
    recommended_index: int = Field(
        ..., ge=0, description="Index of the recommended candidate"
    )


# =============================================================================
# Stage 2: Carton Optimization
# =============================================================================
class CartonOptimizationRequest(BaseModel):
    """Input for carton configuration optimization."""

    simulation_id: uuid.UUID
    package_length_mm: float = Field(..., gt=0)
    package_width_mm: float = Field(..., gt=0)
    package_height_mm: float = Field(..., gt=0)
    package_weight_g: float = Field(..., gt=0)


class CartonConfiguration(BaseModel):
    """Computed carton dimensions and packing metrics."""

    carton_length_mm: float
    carton_width_mm: float
    carton_height_mm: float
    units_per_carton: int = Field(..., ge=1)
    carton_weight_kg: float = Field(
        ..., le=25.0, description="Must not exceed 25 kg (Rule 3)"
    )
    carton_volume_cm3: float


class CartonOptimizationResponse(BaseModel):
    """Carton optimization results."""

    model_config = ConfigDict(from_attributes=True)

    simulation_id: uuid.UUID
    configuration: CartonConfiguration


# =============================================================================
# Stage 3: Pallet Optimization
# =============================================================================
class PalletOptimizationRequest(BaseModel):
    """Input for pallet layout optimization."""

    simulation_id: uuid.UUID
    carton_length_mm: float = Field(..., gt=0)
    carton_width_mm: float = Field(..., gt=0)
    carton_height_mm: float = Field(..., gt=0)
    carton_weight_kg: float = Field(..., gt=0)


class PalletLayout(BaseModel):
    """Computed pallet stacking configuration."""

    cartons_per_layer: int = Field(..., ge=1)
    layers_per_pallet: int = Field(..., ge=1)
    cartons_per_pallet: int = Field(..., ge=1)
    pallet_height_mm: float = Field(
        ..., le=1800.0, description="Must not exceed 1800 mm (Rule 4)"
    )
    total_weight_kg: float


class PalletOptimizationResponse(BaseModel):
    """Pallet optimization results."""

    model_config = ConfigDict(from_attributes=True)

    simulation_id: uuid.UUID
    layout: PalletLayout


# =============================================================================
# Stage 4: Container Optimization
# =============================================================================
class ContainerOptimizationRequest(BaseModel):
    """Input for container loading optimization."""

    simulation_id: uuid.UUID
    cartons_per_pallet: int = Field(..., ge=1)
    pallet_height_mm: float = Field(..., gt=0)
    carton_length_mm: float = Field(..., gt=0)
    carton_width_mm: float = Field(..., gt=0)
    carton_height_mm: float = Field(..., gt=0)
    shipment_quantity: int = Field(..., gt=0)
    units_per_carton: int = Field(..., ge=1)


class ContainerResult(BaseModel):
    """Loading metrics for a single ISO container type."""

    container_type: str = Field(..., description="20GP | 40GP | 40HC")
    utilization_pct: float = Field(..., ge=0, le=100)
    containers_needed: int = Field(..., ge=1)
    pallets_per_container: int
    cartons_per_container: int
    total_units: int
    empty_space_cm3: float
    freight_cost: float


class ContainerOptimizationResponse(BaseModel):
    """Container optimization results — compares all ISO types (Rule 6)."""

    model_config = ConfigDict(from_attributes=True)

    simulation_id: uuid.UUID
    results: list[ContainerResult] = Field(
        ..., description="One entry per container type: 20GP, 40GP, 40HC"
    )
    recommended_type: str = Field(
        ..., description="Best container type by cost/utilization"
    )


# =============================================================================
# Cost Comparison: Current vs AI (Module 7)
# =============================================================================
class ComparisonRequest(BaseModel):
    """Input payload for comparing unoptimized baseline vs AI-optimized metrics."""

    simulation_id: uuid.UUID


class CostBreakdown(BaseModel):
    """Cost breakdown for a single scenario (current or AI-optimized)."""

    package_dimensions: str = Field(..., description="L×W×H in mm")
    carton_dimensions: str = Field(..., description="L×W×H in mm")
    packaging_cost: float
    carton_cost: float
    pallet_cost: float
    freight_cost: float
    material_cost: float
    total_cost: float
    container_utilization: float
    containers_needed: int


class CostComparisonResponse(BaseModel):
    """Side-by-side Current vs AI cost-benefit financial matrix."""

    model_config = ConfigDict(from_attributes=True)

    simulation_id: uuid.UUID
    current: CostBreakdown
    optimized: CostBreakdown
    total_savings: float = Field(..., description="Current total − Optimized total")
    savings_pct: float = Field(..., description="Savings as percentage of current cost")

