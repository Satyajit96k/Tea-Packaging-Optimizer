# Integration Architecture & Data Flow

This document describes the runtime execution layers and data flow mechanisms linking the Next.js frontend and FastAPI backend.

---

## 🏗️ Layered Integration Topology

The data transmission architecture is structured to ensure strict boundaries and high type safety:

```text
                  [ BROWSER LAYER ]
                         │
                         ▼
                  React UI Page
                         │
                         ▼
                  Feature Component
                         │
                         ▼
                   Custom React Hook
                         │
                         ▼
                   TanStack Query
                         │
                         ▼
                    Service Layer
                         │
                         ▼
                   Axios HTTP Client
                         │
                         ▼
           ============================= [ NETWORK ]
                         │
                         ▼
                 FastAPI REST Router
                         │
                         ▼
                 Business Services
                         │
                         ▼
                 SQLAlchemy ORM
                         │
                         ▼
               [ POSTGRESQL DATABASE ]
```

### 1. Browser Presentation & Hooks
- **Page Component:** Defines the page structure (e.g. `/results/[id]/page.tsx`).
- **Feature Component:** Contains business layouts (e.g. `SimulationForm.tsx`).
- **Custom React Hook:** Manages forms, triggers mutations, and handles validation.

### 2. Fetching & Network Layer
- **TanStack Query:** Manages server cache, loading skeleton states, background polling, and cache invalidation.
- **Service Layer:** Standard JavaScript classes mapping REST calls to endpoints.
- **Axios HTTP Client:** Base URL setup, interceptors, request timeout limits, and credentials propagation.

### 3. Backend & DB Engines
- **FastAPI REST Router:** Deserializes JSON payloads, validates schemas, and routes requests.
- **Business Services:** Executes calculations and resolves physical packing configurations.
- **PostgreSQL Database:** Persists application state.
