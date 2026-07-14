# Core Optimization Services Overview

This document details the modular layout of the **AI-Powered Tea Packaging Optimization Platform** core calculation engine. The system utilizes a hybrid model combining strict physical constraints with heuristic scenario evaluation.

---

## ⚙️ The 11 Modular Optimization Services

The system splits the packaging optimization pipeline into 11 isolated, single-responsibility services:

```mermaid
graph TD
    UI[User Input] --> S01[1. Validation Service]
    S01 --> S02[2. Volume Service]
    S02 --> S03[3. Package Generator]
    S03 --> S04[4. Package Evaluation]
    S04 --> S05[5. Carton Optimization]
    S05 --> S06[6. Pallet Optimization]
    S06 --> S07[7. Container Optimization]
    S07 --> S08[8. Cost Engine]
    S08 --> S09[9. Scenario Generator]
    S09 --> S10[10. Ranking Engine]
    S10 --> S11[11. Recommendation Service]
    S11 --> DB[(Save Best Scenario)]
```

### 1. Validation Service (`ValidationService`)
Validates incoming simulation requests against physical and logical ranges (e.g. positive density bounds, standard enum formats).
- **Core constraint:** Wipes out negative parameters before calculations begin.

### 2. Volume Service (`VolumeService`)
Calculates the physical net bulk volume occupied by the tea.
- **Formula:** $\text{Volume} = \text{Weight} / \text{Density}$

### 3. Package Generator (`PackageGenerator`)
Generates a wide spectrum of Candidate Package Dimensions (typically 20–100 distinct size variations) rather than matching only a single static size.
- **Constraint:** Internal package volume must be $\ge$ net bulk tea volume.

### 4. Package Evaluation (`PackageEvaluation`)
Scores each generated package's geometry, calculating:
- Fill ratio (target: 90%–98% to prevent excessive bag vacuuming or compaction damage).
- Material surface usage ($cm^2$).
- Direct material unit manufacturing costs.

### 5. Carton Optimization (`CartonService`)
Computes grid layouts (e.g., $2\times2$, $3\times2$, $4\times3$) for loading packages into standard cardboard shipper boxes.
- **Constraint:** Loaded carton weight cannot exceed **25 kg** to respect manual handling safety standards.

### 6. Pallet Optimization (`PalletService`)
Determines optimal stack heights and overlapping block layouts for loading cartons onto standard pallets.
- **Constraint:** Loaded pallet stack height cannot exceed **1800 mm** to ensure warehouse door clearance.

### 7. Container Optimization (`ContainerService`)
Evaluates volumetric container loading options across the three standard ISO formats: **20GP**, **40GP**, and **40HC**. Compares loading orientations (with/without rotation).

### 8. Cost Engine (`CostService`)
Constructs the complete financial overhead of the scenario:
$$\text{Total Cost} = \text{Packaging} + \text{Carton} + \text{Pallet} + \text{Freight} + \text{Material}$$

### 9. Scenario Generator (`ScenarioGenerator`)
Exhaustively aggregates combinations of candidate packages, cartons, pallets, and container fits into a comprehensive scenario pool (typically 100–500 scenarios evaluated).

### 10. Ranking Engine (`RankingEngine`)
Calculates a weighted utility cost score for each scenario:
$$\text{Score} = \text{Freight } (35\%) + \text{Packaging } (25\%) + \text{Material } (15\%) + \text{Utilization } (15\%) + \text{Empty Space } (10\%)$$

### 11. Recommendation Service (`RecommendationService`)
Sorts the scenarios by score, filters out invalid configurations, and yields the **Top 5** alternative layout candidates along with the winning configuration.
