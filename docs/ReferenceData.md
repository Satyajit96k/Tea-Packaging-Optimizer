# Baseline Reference Data Catalog

This document details the standard lookup reference data loaded during database initialization to establish physical parameters.

---

## 📦 Reference Catalogs

### 1. `packaging_materials`
Provides densities and pricing formulas for raw materials:

| name | density | cost_per_sq_meter |
|:---|:---|:---|
| Paper | 0.0007 | $0.15 |
| Plastic | 0.0009 | $0.25 |
| Metal / Tin | 0.0078 | $0.85 |
| Foil Pouch | 0.0012 | $0.35 |
| Cardboard Box | 0.0006 | $0.20 |

### 2. `package_shapes`
Standard shape mappings:
- `rectangular` (Square/Box)
- `cylindrical` (Round/Tubes)

### 3. `container_types`
Standard internal constraints for ISO cargo shipping containers:

| name | internal_length (mm) | internal_width (mm) | internal_height (mm) | max_payload (kg) | internal_volume (m³) |
|:---|:---|:---|:---|:---|:---|
| **20 GP** | 5898 | 2352 | 2393 | 28200 | 33.2 |
| **40 GP** | 12032 | 2352 | 2393 | 26680 | 67.7 |
| **40 HC** | 12032 | 2352 | 2698 | 26460 | 76.2 |

### 4. `board_grades`
Cardboard carton strength options:
- `3 Ply` (Single Wall)
- `5 Ply` (Double Wall - Standard)
- `7 Ply` (Triple Wall - Heavy Duty)

### 5. `target_markets`
Standard target import destinations:
- `India`
- `Europe`
- `USA`
- `Japan`
- `Middle East`
