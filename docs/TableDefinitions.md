# PostgreSQL Table Definitions

This document details the schema definitions, data types, and structural annotations for all PostgreSQL database tables.

---

## 👥 Business Data

### 1. `users`
Stores user profile information and access authorization credentials.

| Column | Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | UUID | PRIMARY KEY, DEFAULT gen_random_uuid() | Unique identifier |
| `first_name` | VARCHAR(100) | NOT NULL | User first name |
| `last_name` | VARCHAR(100) | NOT NULL | User last name |
| `email` | VARCHAR(320) | NOT NULL, UNIQUE, INDEX | Email and login username |
| `password_hash` | VARCHAR(1024) | NOT NULL | Bcrypt hashed password |
| `role` | VARCHAR(50) | NOT NULL DEFAULT 'analyst' | Role authorization class |
| `created_at` | TIMESTAMP | NOT NULL DEFAULT timezone('utc', now()) | Registration date |
| `updated_at` | TIMESTAMP | NOT NULL DEFAULT timezone('utc', now()) | Last update timestamp |

### 2. `simulations`
Captures input parameter settings for geometric and economic calculation runs.

| Column | Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | UUID | PRIMARY KEY, DEFAULT gen_random_uuid() | Unique identifier |
| `user_id` | UUID | FOREIGN KEY REFERENCES `users(id)`, INDEX | Owner of simulation |
| `tea_density` | DECIMAL(5,4) | NOT NULL, CHECK(tea_density > 0) | Bulk tea density in g/cm³ |
| `package_weight` | DECIMAL(10,2) | NOT NULL, CHECK(package_weight > 0) | Net package weight in grams |
| `shipment_quantity`| INTEGER | NOT NULL, CHECK(shipment_quantity > 0) | Quantity of items to ship |
| `shipment_type` | VARCHAR(50) | NOT NULL | E.g., LCL (Less Container Load), FCL |
| `package_shape_id` | UUID | FOREIGN KEY REFERENCES `package_shapes(id)` | Chosen geometry outline |
| `material_id` | UUID | FOREIGN KEY REFERENCES `packaging_materials(id)` | Packaging material type |
| `target_market_id`| UUID | FOREIGN KEY REFERENCES `target_markets(id)` | Shipping destination country |
| `status` | VARCHAR(50) | NOT NULL DEFAULT 'draft' | Run state (e.g. completed, failed) |
| `created_at` | TIMESTAMP | NOT NULL DEFAULT timezone('utc', now()), INDEX | Creation timestamp |
| `updated_at` | TIMESTAMP | NOT NULL DEFAULT timezone('utc', now()) | Update timestamp |

---

## 📈 Generated Scenarios

### 3. `package_results`
Calculated geometric package configurations generated for a simulation run.

| Column | Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | UUID | PRIMARY KEY | Unique identifier |
| `simulation_id` | UUID | FOREIGN KEY REFERENCES `simulations(id)`, INDEX | Origin simulation |
| `option_rank` | INTEGER | NOT NULL, CHECK(option_rank > 0), INDEX | Rank score (1 = best) |
| `length` | DECIMAL(8,2) | NOT NULL, CHECK(length > 0) | Package length in mm |
| `width` | DECIMAL(8,2) | NOT NULL, CHECK(width > 0) | Package width in mm |
| `height` | DECIMAL(8,2) | NOT NULL, CHECK(height > 0) | Package height in mm |
| `volume` | DECIMAL(12,2) | NOT NULL | Package volume in mm³ |
| `fill_ratio` | DECIMAL(5,2) | NOT NULL, CHECK(fill_ratio <= 100.0) | Tea volume / package volume % |
| `material_usage` | DECIMAL(10,2) | NOT NULL | Surface area in cm² |
| `material_cost` | DECIMAL(10,4) | NOT NULL | Material unit cost |
| `package_cost` | DECIMAL(10,4) | NOT NULL | Total cost per package |

### 4. `carton_results`
Computed carton configurations loaded with simulated package configurations.

| Column | Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | UUID | PRIMARY KEY | Unique identifier |
| `package_result_id`| UUID | FOREIGN KEY REFERENCES `package_results(id)` | Reference package result |
| `carton_length` | DECIMAL(8,2) | NOT NULL, CHECK(carton_length > 0) | Carton length in mm |
| `carton_width` | DECIMAL(8,2) | NOT NULL, CHECK(carton_width > 0) | Carton width in mm |
| `carton_height` | DECIMAL(8,2) | NOT NULL, CHECK(carton_height > 0) | Carton height in mm |
| `units_per_carton`| INTEGER | NOT NULL, CHECK(units_per_carton > 0) | Package units packed inside |
| `carton_weight` | DECIMAL(6,2) | NOT NULL, CHECK(carton_weight <= 25.0) | Weight in kg (Max 25kg constraint) |
| `board_grade_id` | UUID | FOREIGN KEY REFERENCES `board_grades(id)` | Structural carton durability type |

### 5. `pallet_results`
Pallet stacking layout results for a carton run configuration.

| Column | Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | UUID | PRIMARY KEY | Unique identifier |
| `carton_result_id` | UUID | FOREIGN KEY REFERENCES `carton_results(id)` | Origin carton result |
| `cartons_per_layer`| INTEGER | NOT NULL, CHECK(cartons_per_layer > 0) | Layout base units on pallet floor |
| `layers` | INTEGER | NOT NULL, CHECK(layers > 0) | Layer height count |
| `cartons_per_pallet`| INTEGER | NOT NULL | Total cartons per pallet |
| `pallet_height` | DECIMAL(8,2) | NOT NULL, CHECK(pallet_height <= 1800.0) | Total height in mm (Max 1800mm) |
| `pallet_weight` | DECIMAL(8,2) | NOT NULL | Total loaded pallet weight in kg |

### 6. `container_results`
ISO freight container cargo loading allocations.

| Column | Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | UUID | PRIMARY KEY | Unique identifier |
| `pallet_result_id` | UUID | FOREIGN KEY REFERENCES `pallet_results(id)` | Reference pallet layout |
| `container_type_id`| UUID | FOREIGN KEY REFERENCES `container_types(id)` | Chosen ISO container format |
| `cartons_per_container`| INTEGER| NOT NULL | Total cartons loaded in container |
| `utilization` | DECIMAL(5,2) | NOT NULL, CHECK(utilization <= 100.0) | Percentage volume utilized |
| `empty_space` | DECIMAL(12,2) | NOT NULL | Wasted/empty volume in cm³ |
| `freight_cost` | DECIMAL(10,2) | NOT NULL | Port-to-port logistics fee |
| `total_units` | INTEGER | NOT NULL | Total cargo packages shipped |

### 7. `optimization_results`
Main table linking winning design recommendations back to origin simulation runs.

| Column | Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | UUID | PRIMARY KEY, DEFAULT gen_random_uuid() | Unique identifier |
| `simulation_id` | UUID | FOREIGN KEY REFERENCES `simulations(id)`, UNIQUE | Origin simulation |
| `package_result_id`| UUID | FOREIGN KEY REFERENCES `package_results(id)` | Winning package recommendation |
| `carton_result_id` | UUID | FOREIGN KEY REFERENCES `carton_results(id)` | Winning carton configuration |
| `pallet_result_id` | UUID | FOREIGN KEY REFERENCES `pallet_results(id)` | Winning pallet layout config |
| `container_result_id`| UUID | FOREIGN KEY REFERENCES `container_results(id)` | Winning container load |
| `total_cost` | DECIMAL(12,2) | NOT NULL | Sum total logistics run costs |
| `savings` | DECIMAL(12,2) | NOT NULL | Financial savings against baseline |
| `score` | DECIMAL(5,2) | NOT NULL | Combined optimization rank score |
| `recommendation` | TEXT | NOT NULL | Text description of the plan details |
