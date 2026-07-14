# Database Migration & Seeding Plan

This document outlines the deployment process, table migration execution order, and initial data seeding strategy.

---

## 🛠️ Step-by-Step Migration Order

To respect foreign key relationships and resolve table dependency trees, database migrations must execute in the following order:

```text
[Step 01]  users
              │
              ├───────────[Step 02] packaging_materials
              ├───────────[Step 03] package_shapes
              ├───────────[Step 04] container_types
              ├───────────[Step 05] board_grades
              └───────────[Step 06] target_markets
              │
              ▼
[Step 07]  simulations
              │
              ▼
[Step 08]  package_results
              │
              ▼
[Step 09]  carton_results
              │
              ▼
[Step 10]  pallet_results
              │
              ▼
[Step 11]  container_results
              │
              ▼
[Step 12]  optimization_results
```

---

## 🚀 Execution Commands

### 1. Clear Existing Migrations (Optional)
If restructuring from a clean start:
```bash
# Clear any local untracked migrations
Remove-Item -Path "backend/alembic/versions/*" -Exclude ".gitkeep"
```

### 2. Generate and Apply Schema
```bash
# Autogenerate schema revision
alembic revision --autogenerate -m "Refactor database layout to normalized scenario model"

# Run migrations to update PostgreSQL
alembic upgrade head
```

### 3. Load Static Reference Data
Reference data can be seeded using SQL scripts or programmatically during the migration execution inside `seed_data.py`. We recommend running:
```bash
python seed_data.py
```
This script populates reference lookups, creates default users, and loads simulated parameters.
