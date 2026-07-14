# Entity-Relationship (ER) Diagram

This document contains the visual relational model of the database using standard Chen/Crow's Foot notation represented via Mermaid code blocks.

---

## 📊 Crow's Foot Schema Representation

```mermaid
erDiagram
    USERS ||--o{ SIMULATIONS : "initiates"
    USERS {
        uuid id PK
        varchar first_name
        varchar last_name
        varchar email UK
        varchar password_hash
        varchar role
        timestamp created_at
        timestamp updated_at
    }

    PACKAGING_MATERIALS ||--o{ SIMULATIONS : "selected_in"
    PACKAGING_MATERIALS {
        uuid id PK
        varchar name UK
        decimal density_g_cm3
        decimal cost_per_sq_meter
        timestamp created_at
        timestamp updated_at
    }

    PACKAGE_SHAPES ||--o{ SIMULATIONS : "shaped_in"
    PACKAGE_SHAPES {
        uuid id PK
        varchar name UK
        timestamp created_at
        timestamp updated_at
    }

    TARGET_MARKETS ||--o{ SIMULATIONS : "shipped_to"
    TARGET_MARKETS {
        uuid id PK
        varchar name UK
        timestamp created_at
        timestamp updated_at
    }

    SIMULATIONS ||--o{ PACKAGE_RESULTS : "computes"
    SIMULATIONS {
        uuid id PK
        uuid user_id FK
        decimal tea_density
        decimal package_weight
        integer shipment_quantity
        varchar shipment_type
        uuid package_shape_id FK
        uuid material_id FK
        uuid target_market_id FK
        varchar status
        timestamp created_at
        timestamp updated_at
    }

    PACKAGE_RESULTS ||--o{ CARTON_RESULTS : "packed_into"
    PACKAGE_RESULTS {
        uuid id PK
        uuid simulation_id FK
        integer option_rank
        decimal length
        decimal width
        decimal height
        decimal volume
        decimal fill_ratio
        decimal material_usage
        decimal material_cost
        decimal package_cost
        timestamp created_at
        timestamp updated_at
    }

    BOARD_GRADES ||--o{ CARTON_RESULTS : "reinforced_by"
    BOARD_GRADES {
        uuid id PK
        varchar name UK
        timestamp created_at
        timestamp updated_at
    }

    CARTON_RESULTS ||--|| PALLET_RESULTS : "stacked_on"
    CARTON_RESULTS {
        uuid id PK
        uuid package_result_id FK
        decimal carton_length
        decimal carton_width
        decimal carton_height
        integer units_per_carton
        decimal carton_weight
        uuid board_grade_id FK
        timestamp created_at
        timestamp updated_at
    }

    PALLET_RESULTS ||--o{ CONTAINER_RESULTS : "loaded_into"
    PALLET_RESULTS {
        uuid id PK
        uuid carton_result_id FK
        integer cartons_per_layer
        integer layers
        integer cartons_per_pallet
        decimal pallet_height
        decimal pallet_weight
        timestamp created_at
        timestamp updated_at
    }

    CONTAINER_TYPES ||--o{ CONTAINER_RESULTS : "configured_with"
    CONTAINER_TYPES {
        uuid id PK
        varchar name UK
        decimal internal_length
        decimal internal_width
        decimal internal_height
        decimal max_payload
        decimal internal_volume
        timestamp created_at
        timestamp updated_at
    }

    CONTAINER_RESULTS {
        uuid id PK
        uuid pallet_result_id FK
        uuid container_type_id FK
        integer cartons_per_container
        decimal utilization
        decimal empty_space
        decimal freight_cost
        integer total_units
        timestamp created_at
        timestamp updated_at
    }

    SIMULATIONS ||--|| OPTIMIZATION_RESULTS : "resolved_by"
    OPTIMIZATION_RESULTS {
        uuid id PK
        uuid simulation_id FK
        uuid package_result_id FK
        uuid carton_result_id FK
        uuid pallet_result_id FK
        uuid container_result_id FK
        decimal total_cost
        decimal savings
        decimal score
        text recommendation
        timestamp created_at
        timestamp updated_at
    }
```
