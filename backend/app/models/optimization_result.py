"""
OptimizationResult ORM model.

Stores computed physical dimensions and cost outputs from the optimization engine.
Each result represents one candidate scenario for a given Simulation.
ORM only — no business logic per CodingStandards.
"""

import uuid
from datetime import datetime

from sqlalchemy import Boolean, ForeignKey, String, func, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class OptimizationResult(Base):
    """A single optimization scenario result linked to a Simulation."""

    __tablename__ = "optimization_results"

    __table_args__ = (
        CheckConstraint("fill_ratio <= 100.0", name="chk_package_fill_ratio"),
        CheckConstraint("carton_weight_kg <= 25.0", name="chk_carton_weight"),
        CheckConstraint("pallet_height_mm <= 1800.0", name="chk_pallet_height"),
        CheckConstraint("container_utilization <= 100.0", name="chk_container_utilization"),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4,
    )
    simulation_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("simulations.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )

    # =====================================================================
    # Package Dimensions (Step 2–4 of CalculationFormulas)
    # =====================================================================
    package_length: Mapped[float | None] = mapped_column(
        comment="Package length in mm",
    )
    package_width: Mapped[float | None] = mapped_column(
        comment="Package width in mm",
    )
    package_height: Mapped[float | None] = mapped_column(
        comment="Package height in mm",
    )
    fill_ratio: Mapped[float | None] = mapped_column(
        comment="Product volume / Package volume × 100 (%)",
    )
    material_usage_cm2: Mapped[float | None] = mapped_column(
        comment="Surface area of packaging material in cm²",
    )

    # =====================================================================
    # Carton Dimensions (Step 6–8)
    # =====================================================================
    carton_length: Mapped[float | None] = mapped_column(
        comment="Carton length in mm",
    )
    carton_width: Mapped[float | None] = mapped_column(
        comment="Carton width in mm",
    )
    carton_height: Mapped[float | None] = mapped_column(
        comment="Carton height in mm",
    )
    units_per_carton: Mapped[int | None] = mapped_column(
        comment="Floor(Carton volume / Package volume)",
    )
    carton_weight_kg: Mapped[float | None] = mapped_column(
        comment="Total carton weight in kg (must be ≤ 25 kg per Rule 3)",
    )

    # =====================================================================
    # Pallet Layout (Step 9–11)
    # =====================================================================
    cartons_per_layer: Mapped[int | None] = mapped_column(
        comment="Floor(Pallet area / Carton base area)",
    )
    layers_per_pallet: Mapped[int | None] = mapped_column(
        comment="Floor(Max pallet height / Carton height)",
    )
    cartons_per_pallet: Mapped[int | None] = mapped_column(
        comment="cartons_per_layer × layers_per_pallet",
    )
    pallet_height_mm: Mapped[float | None] = mapped_column(
        comment="Total pallet height in mm (must be ≤ 1800 mm per Rule 4)",
    )

    # =====================================================================
    # Container Loading (Step 12–13)
    # =====================================================================
    container_type: Mapped[str | None] = mapped_column(
        String(10),
        comment="ISO container: 20GP | 40GP | 40HC",
    )
    container_utilization: Mapped[float | None] = mapped_column(
        comment="Used volume / Container volume × 100 (%)",
    )
    containers_needed: Mapped[int | None] = mapped_column(
        comment="Total containers required for the shipment",
    )
    empty_space_cm3: Mapped[float | None] = mapped_column(
        comment="Container volume − Used volume (cm³)",
    )

    # =====================================================================
    # Cost Breakdown (Step 14–15)
    # =====================================================================
    packaging_cost: Mapped[float | None] = mapped_column(
        comment="Total packaging material cost",
    )
    freight_cost: Mapped[float | None] = mapped_column(
        comment="Container count × Freight rate",
    )
    total_cost: Mapped[float | None] = mapped_column(
        comment="Sum of all cost components",
    )
    total_savings: Mapped[float | None] = mapped_column(
        comment="Current cost − Optimized cost",
    )

    # =====================================================================
    # Recommendation Flag
    # =====================================================================
    is_recommended: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        comment="True if this is the engine's top recommendation (Rule 10)",
    )

    created_at: Mapped[datetime] = mapped_column(
        server_default=func.now(),
        nullable=False,
    )

    # --- Relationships ---
    simulation: Mapped["Simulation"] = relationship(
        "Simulation",
        back_populates="optimization_results",
    )

    def __repr__(self) -> str:
        return (
            f"<OptimizationResult id={self.id} "
            f"container={self.container_type} "
            f"utilization={self.container_utilization}% "
            f"recommended={self.is_recommended}>"
        )
