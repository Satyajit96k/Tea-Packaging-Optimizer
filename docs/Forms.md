# Form Handlers & Input Validation

The platform uses React Hook Form integrated with Zod schemas to handle forms and validate inputs.

---

## 📋 Input Validation Constraints

Every optimization run requires inputs within valid physical bounds. The forms enforce these constraints using client-side validation before sending data to the API:

| Form Input Field | Type | Validation Schema Rules (Zod) | User Error Message |
|:---|:---|:---|:---|
| **Tea Density** | Decimal | `z.number().positive().min(0.1).max(2.0)` | "Density must be a positive number between 0.1 and 2.0" |
| **Package Weight** | Integer | `z.number().int().positive()` | "Package weight must be a positive integer" |
| **Shipment Quantity** | Integer | `z.number().int().positive().min(1)` | "Quantity must be greater than zero" |
| **Package Shape** | Select | `z.enum(["rectangular", "cylindrical"])` | "Select a valid package shape" |
| **Packaging Material**| Select | `z.string().min(1)` | "Material type selection is required" |
| **Target Market** | Select | `z.string().optional()` | None |

---

## 🛠️ Handler Blueprint Implementation

We combine React Hook Form with Zod schemas using `yup` or `@hookform/resolvers/zod`:

```typescript
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import * as z from "zod";

const simulationSchema = z.object({
  tea_density: z.number().positive({ message: "Density must be positive" }),
  package_weight: z.number().positive({ message: "Weight must be positive" }),
  shipment_quantity: z.number().int().positive({ message: "Quantity must be positive" }),
  package_shape: z.enum(["rectangular", "cylindrical"]),
  packaging_material: z.string().min(1),
  target_market: z.string().optional(),
});

export function useSimulationForm() {
  return useForm<z.infer<typeof simulationSchema>>({
    resolver: zodResolver(simulationSchema),
    defaultValues: {
      tea_density: 0.50,
      package_weight: 250,
      shipment_quantity: 10000,
      package_shape: "rectangular",
      packaging_material: "foil_pouch",
      target_market: "",
    },
  });
}
```
Validation errors are displayed inline under each input field in red text (`text-red-500`).
