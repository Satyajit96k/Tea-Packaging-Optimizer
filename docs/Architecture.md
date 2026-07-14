# Software Architecture

## Architecture Style

The Tea Packaging Optimization Platform follows a layered architecture with separation of concerns.

Presentation Layer

↓

API Layer

↓

Business Logic Layer

↓

Optimization Engine

↓

Repository Layer

↓

Database

---

# Architecture Layers

1. Frontend

Responsible for

- User Interface
- Forms
- Charts
- Tables
- Dashboard

Technology

React
TypeScript
Material UI

---

2. API Layer

Responsible for

- HTTP Endpoints
- Validation
- Authentication
- Response Formatting

Technology

FastAPI

---

3. Service Layer

Responsible for

Business Logic

Contains

- Volume Service
- Package Service
- Carton Service
- Pallet Service
- Container Service
- Cost Service
- Comparison Service

---

4. Optimization Layer

Responsible for

Decision making

Contains

- Algorithms
- Rule Engine
- Cost Engine
- Ranking Engine

---

5. Repository Layer

Responsible for

Database communication only.

No business logic.

---

6. Database

PostgreSQL

Stores

Users

Simulations

Results

History

Reference Data

---