# Responsive Layout & Breakpoint Standards

This document establishes the responsive grid guidelines and mobile scaling rules used across the application.

---

## 📱 Breakpoint Layout Mappings

The system utilizes Tailwind's default breakpoints to adjust configurations across devices:

- **Mobile (< 768px):**
  - Left Sidebar is hidden. Navigation is accessed via a sliding overlay Drawer/Sheet component triggered from the top navigation bar.
  - Multi-column grids (like the Dashboard KPIs or Results cards) collapse into a single vertical stack (`grid-cols-1`).
  - Margins and paddings are reduced to `p-4` to maximize canvas density.

- **Tablet (768px – 1024px):**
  - Sidebar is revealed.
  - KPI panels scale to a 2-column layout (`sm:grid-cols-2`).
  - Table columns hide secondary metadata and show only key attributes (e.g. date, total cost, savings).

- **Desktop (>= 1024px):**
  - Full-density page layout is active (`lg:grid-cols-4`, `p-6`).
  - Standard data grids display all metadata.

---

## ⚡ Collapsing Data Grids

To prevent layout overflows on smaller viewports, tables and grid layouts use horizontal scroll containers (`overflow-x-auto`) or hide columns using Tailwind's responsive classes:

```html
<table className="w-full">
  <thead>
    <tr>
      <th className="px-4 py-2">Simulation ID</th>
      <th className="px-4 py-2 hidden sm:table-cell">Date</th>
      <th className="px-4 py-2 hidden md:table-cell">Container Type</th>
      <th className="px-4 py-2 text-right">Savings</th>
    </tr>
  </thead>
  <tbody>
    <!-- Row records mapping -->
  </tbody>
</table>
```
This guarantees readability across screen sizes.
