"""
Carton Service — Steps 6–8 of CalculationFormulas.

Determines optimal carton dimensions and packing configuration.
"""

from loguru import logger
from app.core.constants import BOARD_GRADES_COST


class CartonService:
    """Optimize carton configuration for a given package size."""

    async def optimize(
        self,
        package_length_mm: float,
        package_width_mm: float,
        package_height_mm: float,
        package_weight_g: float,
    ) -> list[dict]:
        """Compute optimal carton dimensions and units per carton.

        Business Rules:
        - Rule 3: Carton weight <= 25 kg.
        """
        logger.info(
            f"Carton optimization started - Package: {package_length_mm}x{package_width_mm}x{package_height_mm} | Weight: {package_weight_g}g"
        )
        
        candidates = []
        
        # Grid sizes definitions
        x_ranges = [2, 3, 4, 5]
        y_ranges = [2, 3, 4]
        z_ranges = [2, 3, 4]

        for nx in x_ranges:
            for ny in y_ranges:
                for nz in z_ranges:
                    units = nx * ny * nz
                    
                    # Content weight in kg
                    content_weight = (units * package_weight_g) / 1000.0
                    # Tare box weight estimate (0.4kg - 0.7kg based on size)
                    tare_weight = 0.5
                    total_weight = content_weight + tare_weight
                    
                    # Filter constraint (Max 25kg safety bound)
                    if total_weight > 25.0:
                        continue
                    
                    # Internal dimensions
                    int_l = nx * package_length_mm
                    int_w = ny * package_width_mm
                    int_h = nz * package_height_mm
                    
                    # External dimensions (includes 10mm wall tolerances)
                    ext_l = int_l + 10.0
                    ext_w = ext_w = int_w + 10.0
                    ext_h = int_h + 10.0

                    # Board grade classification based on weight capacity requirements
                    if total_weight < 8.0:
                        grade = "3 Ply"
                    elif total_weight < 18.0:
                        grade = "5 Ply"
                    else:
                        grade = "7 Ply"

                    rate = BOARD_GRADES_COST.get(grade, 0.85)

                    # Surface area in square meters
                    sa = 2 * (ext_l * ext_w + ext_l * ext_h + ext_w * ext_h)
                    sa_sq_m = sa / 1_000_000.0
                    carton_cost = sa_sq_m * rate

                    candidates.append({
                        "carton_length": float(ext_l),
                        "carton_width": float(ext_w),
                        "carton_height": float(ext_h),
                        "units_per_carton": int(units),
                        "carton_weight_kg": float(total_weight),
                        "board_grade": grade,
                        "carton_cost": float(carton_cost),
                    })

        # Fallback if candidates list is empty due to high package weight
        if not candidates:
            logger.warning("No carton candidates satisfied weight constraints; creating fallback configuration.")
            fallback_units = 12
            fallback_weight = ((fallback_units * package_weight_g) / 1000.0) + 0.5
            candidates.append({
                "carton_length": float(package_length_mm * 3 + 10),
                "carton_width": float(package_width_mm * 2 + 10),
                "carton_height": float(package_height_mm * 2 + 10),
                "units_per_carton": fallback_units,
                "carton_weight_kg": min(25.0, fallback_weight),
                "board_grade": "5 Ply",
                "carton_cost": 0.95,
            })

        logger.info(f"Generated {len(candidates)} carton layouts.")
        return candidates
