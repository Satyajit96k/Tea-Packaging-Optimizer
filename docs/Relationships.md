# Relational Mappings & Cardinality Rules

This document specifies the parent-child relationships, reference mappings, cascades, delete policies, and cardinality patterns across the schema.

---

## 🔗 Direct Relationships & Delete Policies

### 1. `users` ➔ `simulations`
- **Cardinality:** `1 : Many` (One user can run multiple simulations over time; a simulation must belong to exactly one user).
- **FK Constraint:** `simulations.user_id ➔ users.id`
- **Delete Rule:** `ON DELETE CASCADE` — Deleting a user wipes out their simulations history.

### 2. `simulations` ➔ `package_results`
- **Cardinality:** `1 : Many` (One simulation run evaluates many package dimension configuration variations).
- **FK Constraint:** `package_results.simulation_id ➔ simulations.id`
- **Delete Rule:** `ON DELETE CASCADE` — Deleting a simulation deletes all generated package layout candidates.

### 3. `package_results` ➔ `carton_results`
- **Cardinality:** `1 : Many` (One package design option can pack into different carton structural layouts).
- **FK Constraint:** `carton_results.package_result_id ➔ package_results.id`
- **Delete Rule:** `ON DELETE CASCADE`.

### 4. `carton_results` ➔ `pallet_results`
- **Cardinality:** `1 : 1` (A carton configuration maps to exactly one optimized pallet layout configuration).
- **FK Constraint:** `pallet_results.carton_result_id ➔ carton_results.id`
- **Delete Rule:** `ON DELETE CASCADE`.

### 5. `pallet_results` ➔ `container_results`
- **Cardinality:** `1 : Many` (A pallet layout config is evaluated against multiple container types, e.g. 20GP, 40GP, 40HC).
- **FK Constraint:** `container_results.pallet_result_id ➔ pallet_results.id`
- **Delete Rule:** `ON DELETE CASCADE`.

### 6. `simulations` ➔ `optimization_results`
- **Cardinality:** `1 : 1` (A simulation maps to exactly one winning package layout configuration recommendation).
- **FK Constraint:** `optimization_results.simulation_id ➔ simulations.id`
- **Delete Rule:** `ON DELETE CASCADE`.

---

## 🏷️ Lookup Reference Mappings (Restrict Actions)

To maintain database state integrity, reference lookup values are protected from deletion when referencing data is active.

- **`simulations.material_id ➔ packaging_materials.id`**: `ON DELETE RESTRICT`
- **`simulations.package_shape_id ➔ package_shapes.id`**: `ON DELETE RESTRICT`
- **`simulations.target_market_id ➔ target_markets.id`**: `ON DELETE RESTRICT`
- **`carton_results.board_grade_id ➔ board_grades.id`**: `ON DELETE RESTRICT`
- **`container_results.container_type_id ➔ container_types.id`**: `ON DELETE RESTRICT`

*Example:* You cannot delete a container type (e.g., "40 HC") if there are container results referencing it.
