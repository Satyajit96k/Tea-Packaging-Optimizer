# Database Index Strategy

Indexes are applied to optimize query latency and support sub-5 second responses for analytical lookups and dashboard loads.

---

## ⚡ Query Index Specifications

### 1. Foreign Key Index Coverage
To prevent table lock delays and optimize database joins, index files are added to all foreign keys that participate in cascading deletion paths:
```sql
CREATE INDEX idx_simulations_user_id ON simulations(user_id);
CREATE INDEX idx_package_results_simulation_id ON package_results(simulation_id);
CREATE INDEX idx_carton_results_package_result_id ON carton_results(package_result_id);
CREATE INDEX idx_pallet_results_carton_result_id ON pallet_results(carton_result_id);
CREATE INDEX idx_container_results_pallet_result_id ON container_results(pallet_result_id);
```

### 2. Dashboard Analytics & History Search
Optimizes listing previous runs and computing global dashboard averages:
```sql
-- Speed up sorting user simulations history by date
CREATE INDEX idx_simulations_created_at ON simulations(created_at DESC);

-- Speed up retrieving simulation-specific optimization choices
CREATE UNIQUE INDEX idx_optimization_results_simulation_id ON optimization_results(simulation_id);

-- Speed up comparisons against specific container configurations (e.g. 20GP vs 40GP)
CREATE INDEX idx_container_results_type_id ON container_results(container_type_id);
```

### 3. Scenario Sorting & Rank Lookups
Speeds up displaying the Top-N recommended packaging configurations for user selections:
```sql
-- Speed up finding the best package options
CREATE INDEX idx_package_results_rank ON package_results(simulation_id, option_rank);
```
