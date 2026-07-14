# Reusable UI Component Specifications

This document establishes the UI component styles and specifications to ensure consistency across the application.

---

## 🎨 Component Archetypes

### 1. Buttons (`Button`)
- **Primary Action Button:**
  ```html
  <button className="h-9 px-4 bg-[#1E3D2F] hover:bg-[#162E23] text-white text-sm font-medium rounded-md transition-colors" />
  ```
- **Secondary / Metric Action Button:**
  ```html
  <button className="h-9 px-4 border border-[#E2E8F0] bg-white hover:bg-[#F8F9FA] text-[#0F172A] text-sm font-medium rounded-md transition-colors" />
  ```

### 2. Standard KPI Dashboard Card (`Card`)
Used for quick data aggregations and high-level summaries on the landing page:
```html
<div className="bg-white border border-slate-200 rounded-md p-4 flex flex-col gap-1 shadow-sm">
  <span className="text-xs uppercase tracking-wider text-slate-500 font-medium">Avg Container Utilization</span>
  <span className="text-2xl font-semibold text-slate-900 tracking-tight font-mono">94.2%</span>
</div>
```
- **Constraints:** Sharp `rounded-md` edges, minimal `shadow-sm` shadows, and `font-mono` numbers.

### 3. Status Badge (`Badge`)
For displaying state configurations:
- **Success:** Green background tint (`bg-emerald-50 text-emerald-700 border-emerald-200`).
- **Warning:** Amber background tint (`bg-amber-50 text-amber-700 border-amber-200`).
- **Danger:** Red background tint (`bg-red-50 text-red-700 border-red-200`).

### 4. Skeleton Loader (`Loader`)
Replaces raw page flashes while loading data. It renders flat, pulsing block elements that trace the shapes of the target inputs:
- Tailwind class: `animate-pulse bg-slate-200 rounded-md`.

### 5. Empty State (`EmptyState`)
Displays a neutral icon, brief notice, and a call-to-action button when queries return no records.
