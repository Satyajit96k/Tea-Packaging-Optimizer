# Validation & Business Boundaries Catalog

This document details the checks, thresholds, and boundary validation conditions applied at each stage of the packaging optimization pipeline.

---

## 🛑 Validation Guardrails

| Service Phase | Parameter | Constraint Rule | Violation Consequence |
|:---|:---|:---|:---|
| **ValidationService** | `tea_density` | Must be $> 0.0$ | Throw `HTTP 400 Bad Request` |
| **ValidationService** | `package_weight` | Must be $> 0.0$ | Throw `HTTP 400 Bad Request` |
| **ValidationService** | `shipment_quantity` | Must be $> 0$ | Throw `HTTP 400 Bad Request` |
| **ValidationService** | `package_shape` | Must be `rectangular` or `cylindrical` | Throw `HTTP 422 Unprocessable` |
| **ValidationService** | `packaging_material` | Must exist in MATERIAL_SPECS catalog | Throw `HTTP 422 Unprocessable` |
| **PackageGenerator** | `fill_ratio` | Must be $\ge 90\%$ and $\le 98\%$ | Discard package candidate |
| **CartonService` | `carton_weight` | Must be $\le 25\text{ kg}$ | Discard carton configuration |
| **PalletService** | `pallet_height` | Must be $\le 1800\text{ mm}$ (including 150mm deck) | Discard pallet layout |
| **ContainerService** | `utilization` | Must be $\le 100\%$ | Discard loading candidate |

---

## ⚠️ Warn & Log Thresholds
The system triggers non-blocking logger events for marginal cases:
- **Low Fill Ratio:** If a candidate's fill ratio drops below 92%, log a warning (`logger.warning("Low Fill Ratio")`).
- **Heavy Carton:** If carton weight exceeds 22 kg, log a warning indicating it is close to the 25 kg limit.
- **High Pallet Stacks:** If pallet stack height exceeds 1650 mm, log a warning indicating it is close to the 1800 mm ceiling.
