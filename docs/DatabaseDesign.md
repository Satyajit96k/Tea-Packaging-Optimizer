# Database Architecture Design

This document details the normalized relational database architecture for the **AI-Powered Tea Packaging Optimization Platform**. The schema is engineered to handle multiple users, high-frequency simulations, historical comparisons, and extensive dashboard metrics under strict enterprise constraints.

---

## 🏗️ Architectural Philosophy

The database is partitioned into three logical groups based on operational lifecycle, mutability, and scaling strategies.

```mermaid
graph TD
    subgraph Group1 [Reference Data - Static]
        A[tea_density_reference]
        B[packaging_materials]
        C[package_shapes]
        D[container_types]
        E[board_grades]
        F[target_markets]
    end

    subgraph Group2 [Business Data - Transactional]
        U[users]
        S[simulations]
    end

    subgraph Group3 [Generated Scenarios - High Volume]
        PR[package_results]
        CR[carton_results]
        PL[pallet_results]
        CNR[container_results]
        OR[optimization_results]
    end

    U -->|1:N| S
    S -->|1:N| PR
    PR -->|1:N| CR
    CR -->|1:1| PL
    PL -->|1:N| CNR
    S -->|1:1| OR
    OR -->|Reference| CNR
```

### 1. Static Reference Data (Read-Optimized)
Reference tables act as standard physical limits and business catalog constraints. They are populated during migration and rarely change, making them prime candidates for memory caching (e.g., Redis) to speed up mathematical computations.

### 2. Transactional Business Data (Write-Optimized)
Tracks standard system actors and simulation runs. Contains references to core inputs from user forms.

### 3. Scenario-Based Result Sets (Append-Only)
Instead of overwriting previous records or storing only the single winning configuration, the engine persists **every scenario evaluated**. This yields crucial advantages:
- **Top-N Alternatives:** Analysts can compare candidate designs side-by-side (e.g., Top 5 packaging variations).
- **Explainable Optimization:** Clear analytical proof showing why Scenario A outperformed Scenario B in cost/volume metric benchmarks.
- **Algorithm Retuning:** Past simulation runs can be re-scored retroactively if cost weights or container pricing schemas change, without breaking schema structures.

---

## 🛡️ Enterprise Audit Columns

To meet auditability and compliance standards, every table includes standard transactional metadata fields:
- `created_at` (TIMESTAMP WITHOUT TIME ZONE, default: UTC now)
- `updated_at` (TIMESTAMP WITHOUT TIME ZONE, default: UTC now)
- `created_by` (UUID referencing `users.id`, nullable for initial seeder data)
- `updated_by` (UUID referencing `users.id`, nullable)
