# Data Visualization & Recharts Config

This document outlines the chart specifications and configurations used for data visualization.

---

## 📈 Analytical Visualizations

The platform uses **Recharts** to render vector-based data visualizations:

### 1. Dashboard Savings Trend (`SavingsTrendChart`)
- **Type:** Area/Line Chart.
- **Data Source:** Aggregate values across recent simulations.
- **Visuals:** Warm Amber gradient fill (`#D97706`) with smooth interpolation (`type="monotone"`).
- **Y-Axis:** Cumulative financial savings (USD).

### 2. Container Utilization (`ContainerUtilizationChart`)
- **Type:** Grouped Bar Chart.
- **Data Source:** Volumetric optimization comparisons (20GP vs 40GP vs 40HC).
- **Colors:** Deep Forest Green (`#1E3D2F`) for loaded volume, Slate (`#64748B`) for wasted empty space.
- **Y-Axis:** Percentage volume utilized (capped at 100%).

### 3. Cost Breakdown (`CostBreakdownChart`)
- **Type:** Donut/Pie Chart.
- **Data Source:** Scenario cost structures (Packaging, Carton, Pallet, Freight, and Material).
- **Colors:** Harmonized logistics earth tones (Forest Green, Cardboard Amber, Slate Grey, and Soft Sand).

---

## 📐 Responsive Container Guidelines

To prevent layouts from breaking on resize, every chart is wrapped in Recharts' `ResponsiveContainer`:
```typescript
import { ResponsiveContainer, AreaChart, Area, XAxis, YAxis, Tooltip } from "recharts";

export function SavingsAreaChart({ data }) {
  return (
    <div className="h-72 w-full">
      <ResponsiveContainer width="100%" height="100%">
        <AreaChart data={data}>
          <XAxis dataKey="date" stroke="#64748B" fontSize={11} />
          <YAxis stroke="#64748B" fontSize={11} />
          <Tooltip contentStyle={{ background: "#FFFFFF", borderRadius: "6px" }} />
          <Area type="monotone" dataKey="savings" stroke="#D97706" fill="rgba(217, 119, 6, 0.1)" />
        </AreaChart>
      </ResponsiveContainer>
    </div>
  );
}
```
*Note: Tooltip overlays use sharp `rounded-md` borders to match the design system.*
