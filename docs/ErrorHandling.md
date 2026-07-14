# Error Handling & Propagation Strategy

This document details the unified error classification mapping, request interceptor parsing, and UI recovery strategies.

---

## 🛑 Status Code & Error Classification

API response states map directly to status codes to ensure predictable error handling:

- **`400 Bad Request`**: Validation failures (e.g. negative parameters).
- **`401 Unauthorized`**: Missing, invalid, or expired JWT credentials.
- **`403 Forbidden`**: Insufficient credentials role permissions.
- **`404 Not Found`**: Simulation record does not exist.
- **`422 Unprocessable`**: Business logic constraints violations (e.g., loaded cartons exceed 25kg).
- **`500 Internal Error`**: Unhandled runtime exceptions and database timeouts.

---

## ✉️ Standard API Error payload

Every backend error returns the following JSON structure:
```json
{
  "success": false,
  "message": "Validation failed",
  "errors": [
    "body.tea_density: Density must be positive"
  ],
  "requestId": "uuid-tracker-id",
  "timestamp": "2026-07-14T06:40:00Z"
}
```

---

## 🔄 Axios Error Interception

Axios interceptors format error objects to match this standard payload structure:

```typescript
import axios from "axios";
import { toast } from "sonner";

export interface ApiError {
  success: false;
  message: string;
  errors: string[];
  requestId: string;
  timestamp: string;
}

api.interceptors.response.use(
  (response) => response,
  (error) => {
    let apiError: ApiError = {
      success: false,
      message: "An unexpected error occurred",
      errors: [],
      requestId: "unknown",
      timestamp: new Date().toISOString(),
    };

    if (error.response && error.response.data) {
      apiError = error.response.data;
    } else {
      apiError.message = error.message;
    }

    // Global notifications trigger
    toast.error(apiError.message, {
      description: apiError.errors.join(", "),
    });

    return Promise.reject(apiError);
  }
);
```

---

## 🎨 UI Error States & Fallbacks

- **Form Validation:** Validation errors are displayed inline under each input field in red text (`text-red-500`) using React Hook Form state.
- **Toast Notifications:** Ephemeral network errors trigger `sonner` toast messages.
- **Error Boundaries:** Catastrophic page failures render a fallback state containing details of the exception and a **"Retry"** button to reload the segment.