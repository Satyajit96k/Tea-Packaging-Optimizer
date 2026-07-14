"""
Recommendation & Ranking Service — Steps 10-11 of CalculationFormulas.

Computes composite scenario scores and selects the winning recommendation.
"""

from loguru import logger


class RecommendationService:
    """Evaluate and recommend the winning configurations."""

    @staticmethod
    def rank_and_score_scenarios(
        scenarios: list[dict],
    ) -> list[dict]:
        """Apply weighted utility scoring and rank all scenarios.

        Formula:
        Score = 35% * Freight + 25% * Packaging + 15% * Material + 15% * Util + 10% * Empty
        Lower scores represent better configurations.
        """
        if not scenarios:
            return []

        # Find maximum cost ranges for normalization factors
        max_freight = max((s.get("freight_cost", 1.0) for s in scenarios), default=1.0)
        max_packaging = max((s.get("packaging_cost", 1.0) for s in scenarios), default=1.0)
        max_material = max((s.get("material_cost", 1.0) for s in scenarios), default=1.0)
        
        # Max empty space to normalize
        max_empty = max((s.get("empty_space_cm3", 1.0) for s in scenarios), default=1.0)

        # Avoid zero division
        max_freight = max_freight if max_freight > 0 else 1.0
        max_packaging = max_packaging if max_packaging > 0 else 1.0
        max_material = max_material if max_material > 0 else 1.0
        max_empty = max_empty if max_empty > 0 else 1.0

        scored_scenarios = []
        for s in scenarios:
            # Normalize components (0 to 1)
            norm_freight = s.get("freight_cost", 0.0) / max_freight
            norm_packaging = s.get("packaging_cost", 0.0) / max_packaging
            norm_material = s.get("material_cost", 0.0) / max_material
            
            # Utilization: 0 is best (100% full), 1 is worst (0% full)
            norm_util = 1.0 - (s.get("container_utilization", 0.0) / 100.0)
            norm_empty = s.get("empty_space_cm3", 0.0) / max_empty

            # Compute weighted index
            score = 100.0 * (
                0.35 * norm_freight +
                0.25 * norm_packaging +
                0.15 * norm_material +
                0.15 * norm_util +
                0.10 * norm_empty
            )
            
            s_copy = s.copy()
            s_copy["score"] = float(round(score, 2))
            scored_scenarios.append(s_copy)

        # Sort ascending (lower score is better)
        scored_scenarios.sort(key=lambda x: x["score"])
        
        # Assign ranks
        for i, s in enumerate(scored_scenarios):
            s["option_rank"] = i + 1

        logger.info(f"Successfully ranked and scored {len(scored_scenarios)} scenarios.")
        return scored_scenarios
