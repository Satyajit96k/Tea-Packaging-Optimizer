# Data Fetching & Caching Strategy

The platform uses TanStack Query (React Query) to manage server state, handle asynchronous data fetching, and implement caching.

---

## ⏱️ Cache Expiration Policies

We configure specific cache timelines for each data domain to ensure data is fresh while minimizing server load:

| Query Type | Cache Lifetime (`gcTime`) | Stale Threshold (`staleTime`) | Invalidation Triggers |
|:---|:---|:---|:---|
| **Dashboard Metrics** | 10 minutes | 5 minutes | Manual refresh click |
| **Simulations History** | 5 minutes | 2 minutes | Creating or deleting simulations |
| **Simulation Details** | Infinity | Infinity (until invalidated) | None |
| **Scenario Comparisons**| Infinity | Infinity (until invalidated) | None |

---

## ⚙️ Global Query Client Configuration

The query client is configured in `src/shared/api/query-client.ts` with the following default behaviors:
- **Automatic Retries:** Failed query requests are retried **3 times** with exponential backoff before showing an error state.
- **Refetch on Window Focus:** Disabled (`refetchOnWindowFocus: false`) to prevent unnecessary background requests when switching browser tabs.
- **Network Reconnection Refetch:** Enabled (`refetchOnReconnect: true`) to automatically recover data when connection is restored.

```typescript
import { QueryClient } from "@tanstack/react-query";

export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: 3,
      retryDelay: (attempt) => Math.min(1000 * 2 ** attempt, 10000),
      refetchOnWindowFocus: false,
      refetchOnReconnect: true,
      staleTime: 1000 * 60 * 2, // 2 minutes default
    },
  },
});
```
