"""
Comparison Service — Steps 14–15 of CalculationFormulas.

Computes total logistics cost breakdown and produces "Current vs AI" comparison models.
"""

from loguru import logger


class ComparisonService:
    """Compute cost breakdowns and current-vs-optimized comparisons."""

    async def calculate_total_cost(
        self,
        packaging_cost: float,
        carton_cost: float,
        pallet_cost: float,
        freight_cost: float,
        material_cost: float,
    ) -> dict:
        """Sum all cost components into a total."""
        total = packaging_cost + carton_cost + pallet_cost + freight_cost + material_cost
        logger.info(f"Logistics total cost calculated: ${total:.2f}")
        return {
            "packaging_cost": packaging_cost,
            "carton_cost": carton_cost,
            "pallet_cost": pallet_cost,
            "freight_cost": freight_cost,
            "material_cost": material_cost,
            "total_cost": total,
        }

    async def generate_baseline_scenario(
        self,
        shipment_quantity: int,
        package_cost: float,
        carton_cost: float,
        pallet_cost: float,
        freight_rate: float,
    ) -> dict:
        """Generate a realistic, unoptimized current baseline scenario.

        Simulates loose packing, underutilized containers, and higher material usage.
        """
        # Baseline package cost has 15% wastage markup
        base_pkg_cost = package_cost * 1.15
        total_pkg_cost = shipment_quantity * base_pkg_cost

        # Loose packaging means fewer units per carton, requiring more cartons
        baseline_units_per_carton = 12
        total_cartons = math_ceil_div(shipment_quantity, baseline_units_per_carton)
        total_carton_cost = total_cartons * (carton_cost * 1.25)

        # Loose pallet loading means fewer cartons per pallet
        baseline_cartons_per_pallet = 36
        total_pallets = math_ceil_div(total_cartons, baseline_cartons_per_pallet)
        total_pallet_cost = total_pallets * pallet_cost

        # Sub-optimal container utilization (typically requires 1 extra container)
        baseline_pallets_per_container = 12
        containers_needed = math_ceil_div(total_pallets, baseline_pallets_per_container)
        total_freight_cost = containers_needed * freight_rate

        total_cost = total_pkg_cost + total_carton_cost + total_pallet_cost + total_freight_cost

        return {
            "container_type": "20GP" if containers_needed == 1 else "40GP",
            "containers_needed": containers_needed,
            "container_utilization": 62.5,  # Typical sub-optimal fill
            "packaging_cost": total_pkg_cost,
            "carton_cost": total_carton_cost,
            "pallet_cost": total_pallet_cost,
            "freight_cost": total_freight_cost,
            "material_cost": total_pkg_cost * 0.70, # Material constitutes portion
            "total_cost": total_cost,
        }

    async def compare_scenarios(
        self,
        current_scenario: dict,
        optimized_scenario: dict,
    ) -> dict:
        """Generate the Current vs AI cost-benefit matrix."""
        current_total = current_scenario.get("total_cost", 0.0)
        optimized_total = optimized_scenario.get("total_cost", 0.0)
        
        # Format savings delta
        savings = max(0.0, current_total - optimized_total)
        savings_pct = (savings / current_total * 100.0) if current_total > 0 else 0.0

        logger.info(
            f"Comparison completed - Current: ${current_total:.2f} | AI: ${optimized_total:.2f} | Savings: ${savings:.2f} ({savings_pct:.1f}%)"
        )
        return {
            "current": current_scenario,
            "optimized": optimized_scenario,
            "total_savings": savings,
            "savings_pct": savings_pct,
        }


def math_ceil_div(n: int, d: int) -> int:
    """Helper implementing integer ceiling division."""
    if d == 0:
        return 1
    return (n + d - 1) // d
