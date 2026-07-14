# Frontend Client Architecture

This document outlines the architectural blueprint, state boundaries, rendering strategies, and visual principles for the **Tea Packaging Platform** frontend interface.

---

## 🏗️ Technical Stack Configuration

We construct a modern, high-density, light-theme B2B SaaS dashboard layout:
- **Framework:** Next.js 15 (App Router)
- **Language:** TypeScript (Strict Typings)
- **UI & Layout:** Shadcn UI + Tailwind CSS v4 (Light Archetype)
- **State Management:** Zustand (Client state) + TanStack Query v5 (Server state)
- **Form Handling:** React Hook Form + Zod Schema Validation
- **Visuals & Charts:** Recharts (SVG-based rendering) + Framer Motion (micro-animations)
- **HTTP Client:** Axios (Interceptors, base URLs)

---

## 🔁 Data Flow & Separation of Concerns

To keep pages lightweight and prevent business logic leakage, direct API calls or complex transformations inside app route files are strictly forbidden. The system adheres to a structured, linear flow:

```text
  [User Action] (Clicks Submit)
        │
        ▼
   [Page component] (app/simulation/new/page.tsx)
        │
        ▼
  [Feature component] (features/simulation/SimulationForm.tsx)
        │
        ▼
   [Custom Hook] (features/simulation/useSimulate.ts)
        │
        ▼
   [API Service] (shared/services/simulation.service.ts)
        │
        ▼
    [Axios Client] ➔ (HTTP POST /api/v1/simulations)
```

---

## 🎨 UI Archetype Guardrails

Per **[Design.md](file:///c:/Users/satya/Desktop/tea/frontend/design.md)**, the application deviates from typical "glow-in-the-dark" template styles:
- **Visual Identity:** Logistics-oriented light grey canvas (`#F8F9FA`) with high-contrast panel zones (`#FFFFFF`).
- **Accent Details:** Deep Forest Green (`#1E3D2F` Primary) for primary controls, Warm Amber / Kraft Cardboard (`#D97706` Secondary) for delta/savings states.
- **Borders & Corners:** Sharp `rounded-md` (6px) edges, clean hairline borders (`border-slate-200`), no deep shadows or soft ambient drop shadows.
- **Spacing:** Hard 8px spacing increments for grid alignment.
