# Service Contracts & Typings

This document defines the input and output parameters for each modular service.

---

## 📥 Type Contracts

### 1. `ValidationService`
- **Input:**
  ```typescript
  interface SimulationInput {
    tea_density: number;          // g/cm³
    package_weight: number;       // grams
    shipment_quantity: number;    // units
    package_shape: "rectangular" | "cylindrical";
    packaging_material: string;
    shipment_type: string;
  }
  ```
- **Output:** `Simulation` ORM model instance (throws validation exceptions for errors).

### 2. `VolumeService`
- **Input:** `weight_g: number`, `density_g_cm3: number`
- **Output:** `product_volume_cm3: number`

### 3. `PackageGenerator`
- **Input:** `product_volume_cm3: number`, `package_shape: string`
- **Output:**
  ```typescript
  interface PackageCandidate {
    length: number;  // mm
    width: number;   // mm
    height: number;  // mm
    volume: number;  // mm³
  }
  ```
- **Return Type:** `PackageCandidate[]`

### 4. `PackageEvaluation`
- **Input:** `candidate: PackageCandidate`, `material_cost_sq_m: number`
- **Output:**
  ```typescript
  interface EvaluatedPackage {
    length: number;
    width: number;
    height: number;
    volume: number;
    fill_ratio: number;       // %
    material_usage: number;   // cm²
    material_cost: number;    // $
    package_cost: number;     // $
  }
  ```

### 5. `CartonService`
- **Input:** `pkg: EvaluatedPackage`, `pkg_weight_g: number`
- **Output:**
  ```typescript
  interface CartonCandidate {
    carton_length: number;      // mm
    carton_width: number;       // mm
    carton_height: number;      // mm
    units_per_carton: number;
    carton_weight: number;      // kg
  }
  ```
- **Return Type:** `CartonCandidate[]`

### 6. `PalletService`
- **Input:** `carton: CartonCandidate`
- **Output:**
  ```typescript
  interface PalletCandidate {
    cartons_per_layer: number;
    layers: number;
    cartons_per_pallet: number;
    pallet_height: number;      // mm
    pallet_weight: number;      // kg
  }
  ```
- **Return Type:** `PalletCandidate[]`

### 7. `ContainerService`
- **Input:** `pallet: PalletCandidate`, `carton: CartonCandidate`, `total_shipment_qty: number`
- **Output:**
  ```typescript
  interface ContainerCandidate {
    container_type: string;     // 20GP, 40GP, 40HC
    cartons_per_container: number;
    utilization: number;        // %
    empty_space: number;        // cm³
    freight_cost: number;       // $
    total_units: number;
  }
  ```
- **Return Type:** `ContainerCandidate[]`

### 8. `CostService`
- **Input:** `pkg: EvaluatedPackage`, `carton: CartonCandidate`, `pallet: PalletCandidate`, `container: ContainerCandidate`
- **Output:**
  ```typescript
  interface ScenarioCost {
    packaging_cost: number;
    carton_cost: number;
    pallet_cost: number;
    freight_cost: number;
    material_cost: number;
    total_cost: number;
  }
  ```

### 9. `RankingEngine`
- **Input:** `scenario: EvaluationScenario`
- **Output:** `score: number` (0.0 – 100.0, weighted index where lower is better)
