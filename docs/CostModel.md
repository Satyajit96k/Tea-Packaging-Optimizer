# Logistics Cost Model

This document outlines the formulas and calculations used to compute the total cost of a packaging scenario.

---

## 🧮 Cost Components

Total cost is calculated as the sum of five components:
$$\text{Total Cost} = \text{Packaging Material} + \text{Carton Material} + \text{Pallet Deck} + \text{Freight Logistics}$$

---

## 📐 Formulas & Pricing

### 1. Primary Packaging Cost
- **Surface Area ($A_s$):**
  - *Rectangular:* $A_s = 2 \times (L \times W + L \times H + W \times H) \text{ mm}^2$
  - *Cylindrical:* $A_s = 2 \pi r \times (h + r) \text{ mm}^2$
- **Material Surcharge:**
  - Convert $A_s$ to square meters: $A_{sq\_m} = A_s / 1,000,000$.
  - $\text{Packaging Cost} = \text{Shipment Quantity} \times (A_{sq\_m} \times \text{Material Rate})$.

### 2. Carton Material Cost
- Uses board grade surcharge factors and carton external area:
  - $\text{Carton Cost} = \text{Carton Area in sq m} \times \text{Board Grade Rate} \times \text{Number of Cartons}$.

### 3. Pallet Material Cost
- Standard wooden pallet base fee ($25.0$ per pallet):
  - $\text{Pallets Needed} = \text{Total Cartons} / \text{Cartons Per Pallet}$.
  - $\text{Pallet Cost} = \text{Pallets Needed} \times \$25.0$.

### 4. Ocean Freight Logistics Cost
- Port-to-port container flat rates based on container type:
  - **20GP:** \$2,500.00
  - **40GP:** \$4,500.00
  - **40HC:** \$5,200.00
  - $\text{Freight Cost} = \text{Containers Needed} \times \text{Freight Rate}$.
