# Routing Table & URL Hierarchy

The platform uses Next.js App Router to define paths and manage route parameters.

---

## 🗺️ Route Directory Mapping

| Path | Directory Location | Authentication | Dynamic Parameters | Purpose |
|:---|:---|:---|:---|:---|
| `/` | `src/app/page.tsx` | None | None | Redirects to `/dashboard` or `/login` |
| `/login` | `src/app/(auth)/login/page.tsx` | None | None | Identity credentials check |
| `/dashboard` | `src/app/dashboard/page.tsx` | Required | None | Module 1: System overview and KPI widgets |
| `/simulation/new`| `src/app/simulation/new/page.tsx` | Required | None | Module 2: Setup parameters input form |
| `/results/[id]` | `src/app/results/[id]/page.tsx` | Required | `id: UUID` (Simulation ID) | Modules 3-6: Multi-stage loading metrics |
| `/comparison/[id]`| `src/app/comparison/[id]/page.tsx` | Required | `id: UUID` (Simulation ID) | Module 7: Financial savings comparison matrix |
| `/history` | `src/app/history/page.tsx` | Required | None | Pagination logs list |
| `/settings` | `src/app/settings/page.tsx` | Required | None | User profile constraints config |

---

## 🔒 Route Authorization Rules

1. **Authentication Middleware:** Unauthenticated sessions attempting to access protected layout paths (e.g. `/dashboard`, `/results/*`, `/history`) are redirected to the `/login` route using Next.js `middleware.ts`.
2. **Page Parameter Hydration:** Dynamic page components (e.g. `/results/[id]`) read the dynamic segment using Next.js 15 async page params:
   ```typescript
   export default async function ResultsPage({
     params,
   }: {
     params: Promise<{ id: string }>;
   }) {
     const { id } = await params;
     // Retrieve data using TanStack Query hooks in children
   }
   ```
