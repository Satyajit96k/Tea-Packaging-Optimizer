# Frontend Folder Structure Blueprint

The client code is organized into feature modules (`features/`) and global utilities (`shared/`). Each business feature owns its components, hooks, typings, and api layers to scale cleanly.

---

## 📂 Directory Layout

```text
frontend/
├── src/
│   ├── app/                    # Next.js App Router Segments
│   │   ├── (auth)/             # Authentication route layout and login page
│   │   ├── dashboard/          # /dashboard - KPI charts and recent summaries
│   │   ├── simulation/         # /simulation/new - form configurations
│   │   ├── results/            # /results/[id] - stage geometric configurations
│   │   ├── comparison/         # /comparison/[id] - current vs AI savings matrix
│   │   ├── history/            # /history - search, filter, simulations log
│   │   ├── layout.tsx          # Root font setups and global theme wrappers
│   │   └── page.tsx            # Redirection controller
│   │
│   ├── features/               # Self-contained business features
│   │   ├── dashboard/          # Metrics panels, recent run lists, charts
│   │   ├── simulation/         # Form inputs, schema validation hooks
│   │   ├── comparison/         # Comparison tables, savings gauges
│   │   └── history/            # Search grids, table pagination logic
│   │
│   └── shared/                 # Core cross-cutting components & state
│       ├── components/         # Standard UI elements (Buttons, Inputs, Dialogs)
│       ├── hooks/              # Global hooks (useTheme, useMediaQuery)
│       ├── lib/                # Library configs (Axios instance, queryClient)
│       ├── services/           # REST client classes mapped to FastAPI routes
│       ├── store/              # Zustand global client stores
│       └── types/              # Globally shared TypeScript interface files
```