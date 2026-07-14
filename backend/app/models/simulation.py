"""
Simulation ORM model.

Captures user input parameters for each packaging optimization run.
ORM only — no business logic per CodingStandards.
"""

import uuid
from datetime import datetime

from sqlalchemy import ForeignKey, String, func, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Simulation(Base):
    """A single packaging simulation run with user-provided parameters."""

    __tablename__ = "simulations"

    __table_args__ = (
        CheckConstraint("tea_density > 0.0", name="chk_tea_density"),
        CheckConstraint("package_weight > 0.0", name="chk_package_weight"),
        CheckConstraint("shipment_quantity > 0", name="chk_shipment_quantity"),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4,
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )

    # --- Tea / Shipment Parameters ---
    tea_density: Mapped[float] = mapped_column(
        nullable=False,
        comment="Tea bulk density in g/cm³",
    )
    package_weight: Mapped[float] = mapped_column(
        nullable=False,
        comment="Individual package net weight in grams",
    )
    shipment_quantity: Mapped[int] = mapped_column(
        nullable=False,
        comment="Total number of packages in the shipment",
    )
    package_shape: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        comment="Package geometry: rectangular | cylindrical",
    )
    packaging_material: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="Primary packaging material type",
    )

    created_at: Mapped[datetime] = mapped_column(
        server_default=func.now(),
        nullable=False,
    )

    # --- Relationships ---
    user: Mapped["User"] = relationship(
        "User",
        back_populates="simulations",
    )
    optimization_results: Mapped[list["OptimizationResult"]] = relationship(
        "OptimizationResult",
        back_populates="simulation",
        lazy="selectin",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return (
            f"<Simulation id={self.id} "
            f"tea_density={self.tea_density} "
            f"weight={self.package_weight}g "
            f"qty={self.shipment_quantity}>"
        )
