"""
Pallet Service — Steps 9–11 of CalculationFormulas.

Calculates pallet stacking layout: cartons per layer, layers, and total height.
"""

import math
from loguru import logger
from app.core.constants import PALLET_LENGTH_MM, PALLET_WIDTH_MM, PALLET_MAX_HEIGHT_MM, PALLET_BASE_HEIGHT_MM, PALLET_BASE_WEIGHT_KG


class PalletService:
    """Optimize pallet stacking layout for a given carton configuration."""

    async def optimize(
        self,
        carton_length_mm: float,
        carton_width_mm: float,
        carton_height_mm: float,
        carton_weight_kg: float,
    ) -> list[dict]:
        """Compute pallet layout metrics.

        Business Rules:
        - Rule 4: Pallet height <= 1800 mm.
        """
        logger.info(
            f"Pallet optimization started - Carton: {carton_length_mm}x{carton_width_mm}x{carton_height_mm} | Weight: {carton_weight_kg}kg"
        )
        
        # Calculate cartons per layer for Orientation A (no rotation)
        cx_a = math.floor(PALLET_LENGTH_MM / carton_length_mm)
        cy_a = math.floor(PALLET_WIDTH_MM / carton_width_mm)
        layer_a = cx_a * cy_a

        # Calculate cartons per layer for Orientation B (90 deg rotation)
        cx_b = math.floor(PALLET_LENGTH_MM / carton_width_mm)
        cy_b = math.floor(PALLET_WIDTH_MM / carton_length_mm)
        layer_b = cx_b * cy_b

        # Maximize layer utilization
        cartons_per_layer = max(layer_a, layer_b)
        
        # Fallback to at least 1 if dimensions are large but still physical
        if cartons_per_layer == 0:
            cartons_per_layer = 1

        # Max vertical height available for stacking cartons
        stackable_height_mm = PALLET_MAX_HEIGHT_MM - PALLET_BASE_HEIGHT_MM
        layers = math.floor(stackable_height_mm / carton_height_mm)

        candidates = []

        if layers >= 1:
            total_cartons = cartons_per_layer * layers
            pallet_height = (layers * carton_height_mm) + PALLET_BASE_HEIGHT_MM
            pallet_weight = (total_cartons * carton_weight_kg) + PALLET_BASE_WEIGHT_KG

            candidates.append({
                "cartons_per_layer": int(cartons_per_layer),
                "layers": int(layers),
                "cartons_per_pallet": int(total_cartons),
                "pallet_height_mm": float(pallet_height),
                "pallet_weight_kg": float(pallet_weight),
            })
        else:
            # Fallback if carton is too tall to fit even one layer
            logger.warning(f"Carton height ({carton_height_mm}mm) exceeds stack limit; generating single layer fallback.")
            candidates.append({
                "cartons_per_layer": 1,
                "layers": 1,
                "cartons_per_pallet": 1,
                "pallet_height_mm": carton_height_mm + PALLET_BASE_HEIGHT_MM,
                "pallet_weight_kg": carton_weight_kg + PALLET_BASE_WEIGHT_KG,
            })

        logger.info(f"Generated {len(candidates)} pallet layouts.")
        return candidates
