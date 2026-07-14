"""
Simulation Service — Pipeline Orchestrator.

Coordinates the full optimization workflow across calculation sub-services.
"""

import math
from loguru import logger
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.simulation import Simulation
from app.models.optimization_result import OptimizationResult
from app.services.carton.carton_service import CartonService
from app.services.container.container_service import ContainerService
from app.services.comparison.comparison_service import ComparisonService
from app.services.package.package_service import PackageService
from app.services.pallet.pallet_service import PalletService
from app.services.volume.volume_service import VolumeService
from app.services.recommendation.recommendation_service import RecommendationService


class SimulationService:
    """Orchestrate the complete optimization pipeline for a simulation."""

    def __init__(self) -> None:
        self.volume_service = VolumeService()
        self.package_service = PackageService()
        self.carton_service = CartonService()
        self.pallet_service = PalletService()
        self.container_service = ContainerService()
        self.comparison_service = ComparisonService()
        self.recommendation_service = RecommendationService()

    async def run(self, simulation: Simulation, db: AsyncSession) -> list[OptimizationResult]:
        """Execute the full optimization pipeline and persist result scenarios."""
        logger.info(f"Simulation pipeline run started for ID: {simulation.id}")
        
        # Step 1: Calculate bulk tea product volume
        tea_volume = self.volume_service.calculate_volume(
            weight_g=simulation.package_weight,
            density_g_per_cm3=simulation.tea_density,
        )

        # Step 2: Generate candidate package dimensions
        package_candidates = await self.package_service.optimize(
            product_volume_cm3=tea_volume,
            package_shape=simulation.package_shape,
            packaging_material=simulation.packaging_material,
        )

        scenarios = []

        # Step 3: Loop through packages and optimize cartons
        for p in package_candidates:
            carton_candidates = await self.carton_service.optimize(
                package_length_mm=p["package_length"],
                package_width_mm=p["package_width"],
                package_height_mm=p["package_height"],
                package_weight_g=simulation.package_weight,
            )

            # Step 4: Loop through cartons and optimize pallets
            for c in carton_candidates:
                pallet_candidates = await self.pallet_service.optimize(
                    carton_length_mm=c["carton_length"],
                    carton_width_mm=c["carton_width"],
                    carton_height_mm=c["carton_height"],
                    carton_weight_kg=c["carton_weight_kg"],
                )

                # Step 5: Loop through pallets and optimize containers
                for pl in pallet_candidates:
                    container_candidates = await self.container_service.optimize(
                        cartons_per_pallet=pl["cartons_per_pallet"],
                        pallet_height_mm=pl["pallet_height_mm"],
                        carton_length_mm=c["carton_length"],
                        carton_width_mm=c["carton_width"],
                        carton_height_mm=c["carton_height"],
                        shipment_quantity=simulation.shipment_quantity,
                        units_per_carton=c["units_per_carton"],
                        pallet_weight_kg=pl["pallet_weight_kg"],
                    )

                    # Step 6: Loop through container loading scenarios and calculate costs
                    for co in container_candidates:
                        # Packaging costs
                        total_pkg_cost = simulation.shipment_quantity * p["package_cost"]
                        total_mat_cost = simulation.shipment_quantity * p["material_cost"]
                        
                        # Carton costs
                        total_cartons = math.ceil(simulation.shipment_quantity / c["units_per_carton"])
                        total_carton_cost = total_cartons * c["carton_cost"]

                        # Pallet costs
                        total_pallets = math.ceil(total_cartons / pl["cartons_per_pallet"])
                        total_pallet_cost = total_pallets * 25.0

                        # Freight cost
                        total_freight_cost = co["freight_cost"]

                        # Aggregate cost breakdown
                        cost_breakdown = await self.comparison_service.calculate_total_cost(
                            packaging_cost=total_pkg_cost,
                            carton_cost=total_carton_cost,
                            pallet_cost=total_pallet_cost,
                            freight_cost=total_freight_cost,
                            material_cost=total_mat_cost,
                        )

                        scenarios.append({
                            "simulation_id": simulation.id,
                            "package_length": p["package_length"],
                            "package_width": p["package_width"],
                            "package_height": p["package_height"],
                            "fill_ratio": p["fill_ratio"],
                            "material_usage_cm2": p["material_usage_cm2"],
                            "carton_length": c["carton_length"],
                            "carton_width": c["carton_width"],
                            "carton_height": c["carton_height"],
                            "units_per_carton": c["units_per_carton"],
                            "carton_weight_kg": c["carton_weight_kg"],
                            "cartons_per_layer": pl["cartons_per_layer"],
                            "layers_per_pallet": pl["layers"],
                            "cartons_per_pallet": pl["cartons_per_pallet"],
                            "pallet_height_mm": pl["pallet_height_mm"],
                            "container_type": co["container_type"],
                            "container_utilization": co["container_utilization"],
                            "containers_needed": co["containers_needed"],
                            "empty_space_cm3": co["empty_space_cm3"],
                            "packaging_cost": cost_breakdown["packaging_cost"],
                            "carton_cost": cost_breakdown["carton_cost"],
                            "pallet_cost": cost_breakdown["pallet_cost"],
                            "freight_cost": cost_breakdown["freight_cost"],
                            "material_cost": cost_breakdown["material_cost"],
                            "total_cost": cost_breakdown["total_cost"],
                        })

        # Step 7: Score and rank scenarios
        ranked_scenarios = self.recommendation_service.rank_and_score_scenarios(scenarios)

        # Truncate scenarios pool to Top 10 to keep DB compact
        top_scenarios = ranked_scenarios[:10]

        # Step 8: Save to database
        db_results = []
        for index, rs in enumerate(top_scenarios):
            is_best = (index == 0)
            
            # Retrieve default base rates for comparison delta
            baseline_freight_rate = 4500.0
            baseline = await self.comparison_service.generate_baseline_scenario(
                shipment_quantity=simulation.shipment_quantity,
                package_cost=rs["packaging_cost"] / simulation.shipment_quantity,
                carton_cost=rs["carton_cost"] / max(1, math.ceil(simulation.shipment_quantity / rs["units_per_carton"])),
                pallet_cost=25.0,
                freight_rate=baseline_freight_rate,
            )

            savings = max(0.0, baseline["total_cost"] - rs["total_cost"])

            result_obj = OptimizationResult(
                simulation_id=simulation.id,
                package_length=rs["package_length"],
                package_width=rs["package_width"],
                package_height=rs["package_height"],
                fill_ratio=rs["fill_ratio"],
                material_usage_cm2=rs["material_usage_cm2"],
                carton_length=rs["carton_length"],
                carton_width=rs["carton_width"],
                carton_height=rs["carton_height"],
                units_per_carton=rs["units_per_carton"],
                carton_weight_kg=rs["carton_weight_kg"],
                cartons_per_layer=rs["cartons_per_layer"],
                layers_per_pallet=rs["layers_per_pallet"],
                cartons_per_pallet=rs["cartons_per_pallet"],
                pallet_height_mm=rs["pallet_height_mm"],
                container_type=rs["container_type"],
                container_utilization=rs["container_utilization"],
                containers_needed=rs["containers_needed"],
                empty_space_cm3=rs["empty_space_cm3"],
                packaging_cost=rs["packaging_cost"],
                freight_cost=rs["freight_cost"],
                total_cost=rs["total_cost"],
                total_savings=savings,
                is_recommended=is_best,
            )
            db.add(result_obj)
            db_results.append(result_obj)

        await db.flush()
        logger.info(f"Successfully processed simulation pipeline run. Saved {len(db_results)} options in DB.")
        return db_results
