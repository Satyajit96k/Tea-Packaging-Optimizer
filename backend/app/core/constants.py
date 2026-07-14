"""
Logistical and physical constant catalogs.

Holds dimensions, weights, and costs of container types,
pallet standards, material costs, and target markets.
"""

from typing import Final

# =============================================================================
# Pallet Constants (ISO 1 / EUR standard)
# =============================================================================
PALLET_LENGTH_MM: Final[float] = 1200.0
PALLET_WIDTH_MM: Final[float] = 1000.0
PALLET_MAX_HEIGHT_MM: Final[float] = 1800.0
PALLET_BASE_HEIGHT_MM: Final[float] = 150.0  # Height of the wooden base deck
PALLET_BASE_WEIGHT_KG: Final[float] = 25.0

# =============================================================================
# Container Constants (ISO standard dimensions in mm)
# =============================================================================
CONTAINER_SPECS: Final[dict[str, dict[str, float]]] = {
    "20GP": {
        "length": 5898.0,
        "width": 2352.0,
        "height": 2393.0,
        "max_weight": 28200.0,
        "volume_m3": 33.2,
        "freight_rate": 2500.0,
    },
    "40GP": {
        "length": 12032.0,
        "width": 2352.0,
        "height": 2393.0,
        "max_weight": 26680.0,
        "volume_m3": 67.7,
        "freight_rate": 4500.0,
    },
    "40HC": {
        "length": 12032.0,
        "width": 2352.0,
        "height": 2698.0,
        "max_weight": 26460.0,
        "volume_m3": 76.2,
        "freight_rate": 5200.0,
    },
}

# =============================================================================
# Board Grades Configurations
# =============================================================================
BOARD_GRADES_COST: Final[dict[str, float]] = {
    "3 Ply": 0.50,  # cost per carton
    "5 Ply": 0.85,
    "7 Ply": 1.25,
}

# =============================================================================
# Primary Packaging Material Specifications
# =============================================================================
MATERIAL_SPECS: Final[dict[str, dict[str, float]]] = {
    "foil_pouch": {
        "density": 0.0012,
        "cost_per_sq_meter": 0.35,
    },
    "cardboard_box": {
        "density": 0.0006,
        "cost_per_sq_meter": 0.20,
    },
    "paper_wrap": {
        "density": 0.0007,
        "cost_per_sq_meter": 0.15,
    },
    "tin_canister": {
        "density": 0.0078,
        "cost_per_sq_meter": 0.85,
    },
    "plastic_container": {
        "density": 0.0009,
        "cost_per_sq_meter": 0.25,
    },
}
