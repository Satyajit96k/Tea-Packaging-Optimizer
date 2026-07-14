# Frontend-Backend Integration Workflows

This document outlines the workflow and execution steps for common application scenarios.

---

## 🧪 Simulation Creation & Result Routing

The diagram below details the sequence of events triggered when a user submits a new simulation:

```text
 [ BROWSER ]                                           [ FASTAPI BACKEND ]
SimulationForm ──(1) onSubmit Form Trigger
      │
      ▼
   zod.parse() ──(2) Client Validation check
      │
      ▼
useMutation ──(3) POST /api/v1/simulations ─────────➔ Router Endpoint
                                                             │
                                                             ▼
                                                    SimulationService
                                                             │
                                                             ▼
                                                    Optimization Engine
                                                             │
                                                             ▼
                                                    Database Commit
                                                             │
                                                             ▼
ResultsPage ◄──(5) React Router redirect ◄──(4) Return JSON {id}
      │
      ▼
useQuery ──(6) GET /api/v1/simulations/{id} ───────➔ Returns data
      │
      ▼
Renders Cards, Charts, & Savings
```

---

## 📊 Dashboard Data Hydration

When a user visits the dashboard landing page:
1. `DashboardPage` mounts and triggers the `useDashboardData` query hook.
2. The hook calls `shared/services/dashboard.service.ts` which performs a `GET /api/v1/dashboard` request.
3. FastAPI queries the database, compiles statistics, and returns the data.
4. TanStack Query caches the response for **5 minutes** (`staleTime: 300000`) to prevent redundant network requests.
5. The UI renders the KPI cards and Recharts visualizations using the cached data.

---

## ⚖️ Cost Benefit Comparisons

1. When a user requests a cost comparison for a simulation:
   - The UI requests scenario comparisons by calling `POST /api/v1/comparison`.
   - The backend computes the delta savings between the baseline configuration and the AI-recommended scenario.
   - The results are returned in a side-by-side comparative grid structure.
2. The comparison data is cached until manually invalidated (e.g. when a new simulation run is generated).
