# Scenario Generation Strategy

This document details the combinatoric generation strategy that constructs the search space of packaging layout scenarios.

---

## 🎲 Combinatoric Tree Search Space

To ensure transparency and explainability, the engine generates candidate packaging arrangements across multiple stages. This constructs a searchable scenario tree:

```text
               [Simulation Parameters]
                          │
                          ▼
            [Candidate Packages] (e.g. 5)
             /       │         \
            /        │          \
         Carton A  Carton B    Carton C (e.g. 3 per package)
         /   \      /   \       /   \
       20GP 40HC  20GP 40HC   20GP 40HC (e.g. 3 containers each)
        │     │    │     │     │     │
       [S1]  [S2] [S3]  [S4]  [S5]  [S6] ---> Combined Scenarios Pool
```

### 1. Generating Package Dimension Candidates
For a calculated product volume $V_p$:
- Vary the aspect ratio $\text{Length} : \text{Width} : \text{Height}$ systematically.
- Apply step variations to the package dimensions (e.g. adding 1mm increments to width or height).
- For cylindrical packages, vary the height-to-diameter ratio.
- Keep only candidates that satisfy:
  - $\text{Fill Ratio} \ge 90\%$ and $\le 98\%$
  - Reasonable aspects (e.g. length is not more than 3x the height)

### 2. Generating Carton Packing Candidates
For each surviving package:
- Evaluate different grouping grids inside the carton:
  - Row/Column/Layer configurations: $2\times2\times2$, $3\times2\times2$, $4\times3\times2$, etc.
- Calculate total loaded carton weight:
  - $\text{Carton Weight} = (\text{Package Weight} \times \text{Units}) + \text{Carton Tare Weight}$
- Discard candidates where $\text{Carton Weight} > 25\text{ kg}$.

### 3. Generating Pallet Laying Candidates
For each surviving carton configuration:
- Arrange cartons on the standard pallet deck ($1200\text{mm} \times 1000\text{mm}$).
- Evaluate multiple layouts:
  - **Standard Grid:** Align all cartons in the same direction.
  - **Rotated Grid:** Rotate half the cartons by 90 degrees to interlocking layers.
- Calculate pallet heights. Discard if $\text{Pallet Height} > 1800\text{mm}$.

### 4. Generating Container Load Candidates
For each surviving pallet configuration:
- Fit loaded pallets into standard ISO containers (20GP, 40GP, 40HC).
- Calculate utilization rate and count of containers needed.
