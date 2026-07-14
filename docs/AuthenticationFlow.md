# Client-Side Authentication Flow

This document details the secure session initialization, JWT storage policies, and credentials injection workflow.

---

## 🔒 Session Verification & Request Propagation

We secure communications using OAuth2 JSON Web Tokens (JWT) passed in HTTP headers.

```text
  [ USER ] ──(1) Inputs credentials (email/password)
      │
      ▼
  [LOGIN PAGE] ──(2) POST /api/v1/auth/token
      │
      ▼
  [BACKEND] ──(3) Validates and returns { access_token }
      │
      ▼
  [BROWSER] ──(4) Saves token in localStorage & updates Zustand AuthStore
      │
      ▼
  [API REQUEST] ──(5) Axios interceptor attaches "Authorization: Bearer <token>"
      │
      ▼
  [BACKEND] ──(6) get_current_user dependency validates JWT and runs query
```

---

## 🔄 Axios Authentication Interceptor

To automate request signing, we register a request interceptor on our Axios client instance:

```typescript
import axios from "axios";

export const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1",
  timeout: 10000,
});

api.interceptors.request.use(
  (config) => {
    const token = typeof window !== "undefined" ? localStorage.getItem("access_token") : null;
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);
```

---

## 🚪 Session Expiration Handling

If the backend returns an **`HTTP 401 Unauthorized`** response (indicating the JWT has expired), a response interceptor automatically handles session cleanup:
- Clears the expired token from `localStorage`.
- Resets the Zustand `AuthStore`.
- Redirects the user to the `/login` page.
