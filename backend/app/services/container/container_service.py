"""
Container Service — Steps 12–13 of CalculationFormulas.

Compiles shipping container loading plans across standard ISO formats.
"""

import math
from loguru import logger
from app.core.constants import CONTAINER_SPECS


class ContainerService:
    """Compare container loading scenarios across ISO container types."""

    async def optimize(
        self,
        cartons_per_pallet: int,
        pallet_height_mm: float,
        carton_length_mm: float,
        carton_width_mm: float,
        carton_height_mm: float,
        shipment_quantity: int,
        units_per_carton: int,
        pallet_weight_kg: float,
    ) -> list[dict]:
        """Evaluate all container types and compile container candidate plans.

        Business Rules:
        - Rule 5: Maximize container utilization.
        - Rule 6: Only ISO containers (20GP, 40GP, 40HC).
        """
        logger.info(
            f"Container optimization started - Units: {shipment_quantity} | Pallet Height: {pallet_height_mm}mm | Weight: {pallet_weight_kg}kg"
        )
        
        # Calculate total logistics scope
        total_cartons = math.ceil(shipment_quantity / units_per_carton)
        total_pallets = math.ceil(total_cartons / cartons_per_pallet)
        
        candidates = []

        for name, spec in CONTAINER_SPECS.items():
            c_len = spec["length"]
            c_wid = spec["width"]
            c_hei = spec["height"]
            c_vol = spec["volume_m3"]
            c_payload = spec["max_weight"]
            c_rate = spec["freight_rate"]

            # Vertical clearance check
            if pallet_height_mm > c_hei:
                continue

            # Standard floor layout options
            px_a = math.floor(c_len / 1200.0)
            py_a = math.floor(c_wid / 1000.0)
            pallets_layer_a = px_a * py_a

            px_b = math.floor(c_len / 1000.0)
            py_b = math.floor(c_wid / 1200.0)
            pallets_layer_b = px_b * py_b

            pallets_floor = max(pallets_layer_a, pallets_layer_b)

            # Double stacking logic
            stack_multiplier = 1
            if pallet_height_mm * 2 <= c_hei:
                stack_multiplier = 2

            pallets_per_container = pallets_floor * stack_multiplier
            
            if pallets_per_container == 0:
                pallets_per_container = 1

            # Container count required
            containers_needed = math.ceil(total_pallets / pallets_per_container)
            if containers_needed == 0:
                containers_needed = 1

            # Weight capacity check
            total_loaded_weight = (total_pallets * pallet_weight_kg) / containers_needed
            if total_loaded_weight > c_payload:
                # Add extra container if payload weight limit exceeded
                containers_needed += 1

            # Volumetric calculations
            # Single pallet volume in m³
            pallet_volume_m3 = (1.2 * 1.0 * (pallet_height_mm / 1000.0))
            total_pallet_volume_m3 = total_pallets * pallet_volume_m3
            
            total_capacity_volume_m3 = containers_needed * c_vol
            utilization = (total_pallet_volume_m3 / total_capacity_volume_m3) * 100.0
            
            # Wasted space in cm³
            empty_space = (total_capacity_volume_m3 - total_pallet_volume_m3) * 1_000_000.0
            freight_cost = containers_needed * c_rate

            candidates.append({
                "container_type": name,
                "container_utilization": float(min(100.0, utilization)),
                "containers_needed": int(containers_needed),
                "empty_space_cm3": float(max(0.0, empty_space)),
                "freight_cost": float(freight_cost),
                "total_units": int(shipment_quantity),
            })

        logger.info(f"Generated {len(candidates)} container matches.")
        return candidates
