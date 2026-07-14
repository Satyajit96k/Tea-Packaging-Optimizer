# API Layer & Fetch Services

The platform isolates API calls from UI components by wrapping endpoints in typed services and React Query hooks.

---

## 🛠️ Interceptors & Instance Setup

We configure a centralized Axios client instance in `shared/lib/api-client.ts` to manage default parameters:
- **Base URL:** Loaded from the environment variable (`NEXT_PUBLIC_API_URL`).
- **Headers:** Automatically attaches the JWT bearer token from storage to outbound requests:
  ```typescript
  api.interceptors.request.use((config) => {
    const token = localStorage.getItem("access_token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  });
  ```

---

## 🔗 Endpoint Service Mappings

Endpoints are mapped to static methods on dedicated service classes inside `shared/services/`:

### 1. `SimulationService` (`simulation.service.ts`)
- `POST /simulations` ➔ Triggers a new optimization pipeline run.
- `GET /simulations` ➔ Fetches page-filtered historical optimization records.
- `GET /simulations/{id}` ➔ Fetches details of a single calculation run by ID.

### 2. `DashboardService` (`dashboard.service.ts`)
- `GET /dashboard` ➔ Fetches general analytics statistics.

---

## 🔄 TanStack Query Hooks Wrapper

We use custom hooks to wrap REST service class methods, managing cache states and loading statuses:

```typescript
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { simulationService } from "@/shared/services/simulation.service";

export function useSimulationsList(page: number, size: number) {
  return useQuery({
    queryKey: ["simulations", page, size],
    queryFn: () => simulationService.getSimulations(page, size),
  });
}

export function useCreateSimulation() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: simulationService.createSimulation,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["simulations"] });
    },
  });
}
```
This decouples components from async side-effects.
