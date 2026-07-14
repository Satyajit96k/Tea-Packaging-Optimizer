# Scenario Scoring & Ranking Algorithm

This document defines the mathematical scoring mechanism used by the **Ranking Engine** to evaluate scenarios.

---

## ⚖️ Evaluation Weights

The system uses a weighted index formula. **Lower scores are better**, representing more optimized cost profiles and higher space efficiency.

| Metric | Weight | Metric Range | Objective |
|:---|:---|:---|:---|
| **Freight Cost** | $35\%$ | Total ocean logistics cost | Minimize |
| **Packaging Cost** | $25\%$ | Unit package cost $\times$ quantity | Minimize |
| **Material Cost** | $15\%$ | Raw packaging material cost | Minimize |
| **Container Utilization** | $15\%$ | Volumetric container fill ratio | Maximize |
| **Empty Space** | $10\%$ | Wasted volume in container | Minimize |

---

## 🧮 Scoring Formulas

For a scenario candidate $i$:

### 1. Normalize Cost Values
Costs are normalized relative to the maximum observed cost in the scenario pool to obtain a range of $[0.0, 1.0]$:
$$\bar{C}_{freight} = \frac{C_{freight, i}}{\max(C_{freight})}$$
$$\bar{C}_{packaging} = \frac{C_{packaging, i}}{\max(C_{packaging})}$$
$$\bar{C}_{material} = \frac{C_{material, i}}{\max(C_{material})}$$

### 2. Normalize Space Utilization Values
Space efficiency parameters are converted where 0 is optimal and 1 is worst:
$$\bar{U}_{container} = 1.0 - \left( \frac{\text{Utilization \%}}{100.0} \right)$$
$$\bar{S}_{empty} = \frac{\text{Empty Space } cm^3}{\text{Total Container Volume } cm^3}$$

### 3. Compute Total Weighted Utility Score
$$\text{Score}_i = 100 \times \left( 0.35 \bar{C}_{freight} + 0.25 \bar{C}_{packaging} + 0.15 \bar{C}_{material} + 0.15 \bar{U}_{container} + 0.10 \bar{S}_{empty} \right)$$

The scenarios are sorted by score ascending. The scenario with the **lowest score** is selected as the recommended layout.
