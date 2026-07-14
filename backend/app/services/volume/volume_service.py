"""
Volume Service — Step 1 of CalculationFormulas.

Calculates product volume from weight and density.
Single responsibility: Volume = Weight / Density.
"""

from loguru import logger


class VolumeService:
    """Compute tea product volume from physical parameters."""

    @staticmethod
    def calculate_volume(weight_g: float, density_g_per_cm3: float) -> float:
        """Calculate product volume.

        Args:
            weight_g: Package net weight in grams.
            density_g_per_cm3: Tea bulk density in g/cm³.

        Returns:
            Product volume in cm³.
        """
        if density_g_per_cm3 <= 0:
            logger.warning(f"Invalid Density encountered: {density_g_per_cm3}")
            raise ValueError(f"Density must be positive, got {density_g_per_cm3}")
        if weight_g <= 0:
            logger.warning(f"Negative Weight encountered: {weight_g}")
            raise ValueError(f"Weight must be positive, got {weight_g}")

        volume = weight_g / density_g_per_cm3
        logger.info(
            f"Calculated Volume - Weight: {weight_g}g | Density: {density_g_per_cm3}g/cm³ -> Volume: {volume}cm³"
        )
        return volume
