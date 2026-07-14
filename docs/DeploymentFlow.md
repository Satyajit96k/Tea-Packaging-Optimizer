# Deployment & Environment Configuration

This document outlines the build process, Docker container orchestration, and production environment configuration.

---

## 🐋 Containerized Orchestration

We use Docker Compose to define the production stack, consisting of three isolated service layers:

```text
                  [ BROWSER CLIENT ]
                         │
                         ▼
             [ Container 1: frontend ]
             Next.js 15 (Port: 3000)
             Reads NEXT_PUBLIC_API_URL
                         │
                         ▼
             [ Container 2: backend ]
             FastAPI / Uvicorn (Port: 8000)
             Reads DATABASE_URL & SECRET_KEY
                         │
                         ▼
             [ Container 3: database ]
             PostgreSQL 16 (Port: 5432)
```

---

## ⚙️ Production Environment Variables

### 1. Backend variables (`.env`)
- **`DATABASE_URL`:** PostgreSQL connection string (`postgresql+asyncpg://user:pass@db:5432/db`).
- **`SECRET_KEY`:** Cryptographic key for signing JWTs.
- **`DEBUG`:** Set to `false` in production.
- **`CORS_ORIGINS`:** Restricts API access to authorized domains (e.g. `["https://tea-optimizer.innovacio.com"]`).

### 2. Frontend variables (`.env.production`)
- **`NEXT_PUBLIC_API_URL`:** public HTTP API base URL of the FastAPI gateway.

---

## 🏗️ Production Build Sequence

During deployment, the services build sequentially:
1. **Database Initialization:** The database container starts and waits for connections.
2. **Backend Migrations:** The backend runs `alembic upgrade head` before starting the Uvicorn worker process.
3. **Frontend Compilation:** Next.js compiles the production build (`next build`), baking the `NEXT_PUBLIC_API_URL` variable into the static bundle.
