# AI-Powered Tea Packaging Optimization Platform

An automated multi-stage logistical optimization system designed for the tea packaging and export industry. The platform calculates optimal consumer pouch dimensions, carton packaging box sizes, pallet stacking configurations, and ocean freight container loading models to maximize space utilization (₹) and minimize shipping costs.

---

## 1. Project Overview & Logistical Mathematics

Bulk tea leaves have low density (light weight but large volume). Traditional packaging and freight shipping result in massive cargo waste (shipping empty air), excess cardboard material consumption, and high container transportation fees. 

To solve this, this platform implements a sequential 4-stage optimization pipeline:
1. **Pouch Design (Stage 1):** Dynamically calculates consumer packet dimensions and achieves a 90%+ fill ratio based on tea density parameters, minimizing raw foil surface usage.
2. **Shipping Box Design (Stage 2):** Solves packing layouts of pouches inside secondary boxes. Selects structural cardboard thickness (3-Ply, 5-Ply, or 7-Ply) while keeping box weight under the 25 kg safety limit.
3. **Pallet Loading Layout (Stage 3):** Determines spatial arrangement layouts of boxes stacked on wooden pallets to maximize load without exceeding the 1.8-meter port safety height limit.
4. **Container Loading (Stage 4):** Evaluates standard shipping container specifications (20GP, 40GP, 40HC) to select the configuration that requires the fewest containers and yields the highest volumetric space utilization.

The application computes the financial savings matrix (Before and After Savings Comparison) showing cost deltas for pouch materials, carton boxes, pallets, ocean freight, and total logistics operations in Indian Rupees (₹).

---

## 2. Technical Stack

* **Frontend Portal:** Next.js 15 (App Router, React, TypeScript), Tailwind CSS, Zustand (State Management), TanStack Query v5, Axios.
* **Backend Engine:** FastAPI (Python), SQLAlchemy ORM, Pydantic v2 (Validation), Alembic (DB Migrations), SQLite (Local database).
* **Security:** JWT Auth tokens, bcrypt password hashing.

---

## 3. Database Schema

The SQLite database comprises three relational tables:
1. **`users`:** Stores system access accounts with email indices.
2. **`simulations`:** Records tea density (g/cm³), packet weight (g), shipment quantity, shape, and material parameters.
3. **`optimization_results`:** Houses the top 10 calculated scenario designs linked to a simulation run, storing pouch sizes, box configurations, stacking layers, container types, utilization percentages, and cost breakdowns.

```mermaid
erDiagram
    users ||--o{ simulations : runs
    simulations ||--o{ optimization_results : creates
    
    users {
        uuid id PK
        string email
        string hashed_password
        datetime created_at
    }
    
    simulations {
        uuid id PK
        uuid user_id FK
        float tea_density
        float package_weight
        int shipment_quantity
        string package_shape
        string packaging_material
        datetime created_at
    }
    
    optimization_results {
        uuid id PK
        uuid simulation_id FK
        float package_length
        float package_width
        float package_height
        float fill_ratio
        float material_usage_cm2
        float carton_length
        float carton_width
        float carton_height
        int units_per_carton
        float carton_weight_kg
        int cartons_per_layer
        int layers_per_pallet
        int cartons_per_pallet
        float pallet_height_mm
        string container_type
        float container_utilization
        int containers_needed
        float empty_space_cm3
        float packaging_cost
        float freight_cost
        float total_cost
        float total_savings
        boolean is_recommended
        datetime created_at
    }
```

---

## 4. Local Setup Guide

Follow these steps to run the backend and frontend servers on your local machine:

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create and activate a Python virtual environment:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run database migrations:
   ```bash
   alembic upgrade head
   ```
5. Seed initial mock data:
   ```bash
   python seed_data.py
   ```
6. Start the FastAPI backend server:
   ```bash
   uvicorn app.main:app --reload
   ```
   * The server runs on `http://localhost:8000`.

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd ../frontend
   ```
2. Install npm packages:
   ```bash
   npm install
   ```
3. Start the Next.js development server:
   ```bash
   npm run dev
   ```
   * The application runs on `http://localhost:3000`.

---

## 5. API Documentation

Once the backend FastAPI server is running, the interactive Swagger UI (OpenAPI standard) is available at:
👉 **[FastAPI Swagger UI Docs](http://localhost:8000/docs)**

This provides interactive documentation and testing for all endpoints:
* `POST /api/v1/auth/register` (Register accounts)
* `POST /api/v1/auth/token` (Obtain JWT tokens)
* `POST /api/v1/simulations` (Create new optimization simulation)
* `GET /api/v1/simulations` (Fetch simulation logs)
* `GET /api/v1/simulations/{id}` (Get deep layout details)
* `POST /api/v1/comparison` (Compute cost savings matrix)
