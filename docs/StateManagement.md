# Client State Management

The platform separates server-persisted data (managed by TanStack Query) from transient client state (managed by Zustand).

---

## 📦 Zustand Store Segregations

Client-side state is split into isolated stores inside `shared/store/`:

### 1. `AuthStore` (`auth.store.ts`)
Tracks active user session metadata and token states:
```typescript
interface AuthState {
  user: { email: string; role: string } | null;
  token: string | null;
  setSession: (user: AuthState["user"], token: string | null) => void;
  clearSession: () => void;
}
```

### 2. `ThemeStore` (`theme.store.ts`)
Manages display preferences (Light/Dark mode) in sync with the `next-themes` package:
```typescript
interface ThemeState {
  theme: "light" | "dark" | "system";
  setTheme: (theme: "light" | "dark" | "system") => void;
}
```

### 3. `SidebarStore` (`sidebar.store.ts`)
Manages the mobile sliding drawer menu state:
```typescript
interface SidebarState {
  isOpen: boolean;
  setOpen: (open: boolean) => void;
  toggle: () => void;
}
```

### 4. `SimulationDraftStore` (`simulation-draft.store.ts`)
Caches simulation input form data locally so user configurations are not lost if they navigate away:
```typescript
interface SimulationDraftState {
  draft: Record<string, any>;
  saveDraft: (data: Record<string, any>) => void;
  clearDraft: () => void;
}
```

### 5. `UserPreferencesStore` (`user-preferences.store.ts`)
Manages local configuration parameters (e.g. standard units like cm vs inches, dashboard filter presets).

---

## 🔀 Server-Client State Boundaries

To avoid state sync issues, we enforce the following rules:
- **Server State:** Do not mirror API query returns (e.g. simulations list, optimization details) in Zustand. Components should read directly from TanStack Query's cache (`useQuery`).
- **Client State:** Zustand should only manage UI states (e.g. active layout views, sidebar toggles, settings preferences) and session identity configurations.
