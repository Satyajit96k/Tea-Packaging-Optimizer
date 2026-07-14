# Schema Constraints & Business Validations

Database constraints are enforced at the PostgreSQL engine layer to prevent dirty writes or invalid telemetry records.

---

## 🛑 Data Integrity Rules

### 1. `simulations` Validation Bounds
Ensures calculations are performed with logical, non-zero physical parameters:
```sql
ALTER TABLE simulations ADD CONSTRAINT chk_tea_density CHECK (tea_density > 0.0);
ALTER TABLE simulations ADD CONSTRAINT chk_package_weight CHECK (package_weight > 0.0);
ALTER TABLE simulations ADD CONSTRAINT chk_shipment_quantity CHECK (shipment_quantity > 0);
```

### 2. `package_results` Volume limits
Ensures package sizes are positive and fill ratios cannot physically exceed 100% capacity:
```sql
ALTER TABLE package_results ADD CONSTRAINT chk_package_fill_ratio CHECK (fill_ratio <= 100.0);
ALTER TABLE package_results ADD CONSTRAINT chk_package_length CHECK (length > 0.0);
ALTER TABLE package_results ADD CONSTRAINT chk_package_width CHECK (width > 0.0);
ALTER TABLE package_results ADD CONSTRAINT chk_package_height CHECK (height > 0.0);
```

### 3. `carton_results` Safety Limits
Limits standard carton boxes to safe handling parameters:
```sql
ALTER TABLE carton_results ADD CONSTRAINT chk_carton_units CHECK (units_per_carton > 0);
ALTER TABLE carton_results ADD CONSTRAINT chk_carton_weight CHECK (carton_weight <= 25.0);
```
*(Rule 3: Carton weight cannot exceed 25 kg for manual loading safety).*

### 4. `pallet_results` Height Constraints
Prevents warehouse rack spacing conflicts:
```sql
ALTER TABLE pallet_results ADD CONSTRAINT chk_pallet_height CHECK (pallet_height <= 1800.0);
```
*(Rule 4: Pallet height cannot exceed 1800 mm to clear overhead clearance doors).*

### 5. `container_results` Space Limits
Utilization rates cannot exceed 100%:
```sql
ALTER TABLE container_results ADD CONSTRAINT chk_container_utilization CHECK (utilization <= 100.0);
```
