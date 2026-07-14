# Project Submission Portfolio: Tea Packaging Optimization Platform

This document serves as the unified submission file containing all deliverables, technical architecture specifications, API documentation, local installation guidelines, and verification resources.

---

## 🔗 Submission Details & Repositories

* **GitHub Repository:** [https://github.com/Satyajit96k/Tea-Packaging-Optimizer](https://github.com/Satyajit96k/Tea-Packaging-Optimizer)
* **API Documentation UI (Swagger):** `http://localhost:8000/docs`
* **Local Web Interface Address:** `http://localhost:3000/`

---

## 🛠️ Section 1: Setup & Launch Guide

### 1. Backend Server Installation (FastAPI & SQLite)
Navigate to the `backend` directory, initialize the environment, install requirements, and run db migrations:
```bash
cd backend
python -m venv .venv

# On Windows (PowerShell):
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
alembic upgrade head
python seed_data.py
uvicorn app.main:app --reload
```
* **Status:** Backend starts at `http://localhost:8000`.

### 2. Frontend Portal Installation (Next.js 15)
Open a new terminal, navigate to the `frontend` directory, install packages, and start the Next.js development server:
```bash
cd frontend
npm install
npm run dev
```
* **Status:** Frontend website runs at `http://localhost:3000`.

---

## 🗄️ Section 2: Relational Database Schema

The SQLite database structure includes three tables, managing system credentials, simulation inputs, and recommended optimization outputs:

### 1. Database Entity Diagram
```mermaid
erDiagram
    users ||--o{ simulations : creates
    simulations ||--o{ optimization_results : contains
    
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

### 2. Table Schemas
* **`users`**: Registers access credentials. Columns include unique string index `email`, cryptographic `hashed_password`, and creation date indices.
* **`simulations`**: Stores density values (g/cm³), Target Package Weight (g), target Shipment Volume (Units to ship), pouch Shape, and Material specifications.
* **`optimization_results`**: Links calculated scenarios to a simulation run, documenting pouch sizes (mm), secondary carton box layouts, pallet stacking configurations (layers and counts), container specifications (20GP, 40GP, 40HC), and consolidated financial cost structures (₹).

---

## 🔌 Section 3: REST API Specifications (OpenAPI/Swagger)

The platform exposes endpoints grouped into five modules to manage authentication, optimization simulations, cost models, and dashboards:

### 1. Authentication Endpoints
* **`POST /api/v1/auth/register`**
  * *Purpose:* Registers a new user.
  * *Payload:* `{ "email": "user@example.com", "password": "securepassword" }`
  * *Response:* Newly created user metadata.
* **`POST /api/v1/auth/token`**
  * *Purpose:* Validates credentials and returns a secure JWT access token.
  * *Payload:* Standard OAuth2 Form Data (Username/Password).
  * *Response:* `{ "access_token": "JWT_TOKEN_STRING", "token_type": "bearer" }`

### 2. Simulation & History Logs
* **`POST /api/v1/simulations`**
  * *Purpose:* Performs the 4-stage optimization pipeline and saves results.
  * *Headers:* `Authorization: Bearer <token>`
  * *Payload:*
    ```json
    {
      "tea_density": 0.5,
      "package_weight": 250,
      "shipment_quantity": 10000,
      "package_shape": "rectangular",
      "packaging_material": "foil"
    }
    ```
  * *Response:* Generated simulation run ID and list of computed optimization configurations.
* **`GET /api/v1/simulations`**
  * *Purpose:* Retrieves all past simulation runs completed by the user.
  * *Response:* Paginated checklist of historical runs.
* **`GET /api/v1/simulations/{simulation_id}`**
  * *Purpose:* Retrieves details for a specific simulation run, including its top-scoring recommendation scenarios.

### 3. Step-by-Step Optimization Enpoints
* **`POST /api/v1/optimize/package`**
  * *Purpose:* Solves Stage 1 (Pouch Design size calculations).
* **`POST /api/v1/optimize/carton`**
  * *Purpose:* Solves Stage 2 (Pouches packing into carton boxes).
* **`POST /api/v1/optimize/pallet`**
  * *Purpose:* Solves Stage 3 (Cartons palletization stack layers).
* **`POST /api/v1/optimize/container`**
  * *Purpose:* Solves Stage 4 (Pallet layouts inside ocean containers).

### 4. Cost Matrix Comparison
* **`POST /api/v1/comparison`**
  * *Purpose:* Compares unoptimized baseline settings against the AI-optimized configuration.
  * *Payload:* `{ "simulation_id": "UUID_STRING" }`
  * *Response:* Side-by-side cost details (pouches, cartons, pallets, and shipping costs) in Indian Rupees (₹) with saved percentage deltas.

### 5. Platform Diagnostics
* **`GET /api/v1/dashboard`**
  * *Purpose:* Fetches high-level KPIs (Total savings accumulated in ₹, total runs, active container efficiency levels).
* **`GET /health`**
  * *Purpose:* Lightweight health check endpoint verifying database connectivity.

---

## 📹 Section 4: Application Media & Screenshots

### 1. E2E Demonstration Video
We have captured an E2E web browser walkthrough showcasing user registration, logging in, generating simulations, viewing Step 1-4 diagrams, and examining the side-by-side Before/After savings matrix:
* **Recording file:** [E2E Walkthrough Video (10MB)](file:///C:/Users/satya/.gemini/antigravity-ide/brain/2c78dca2-ed98-4e27-afa1-524236efc1da/test_user_flow_1784042651304.webp)

### 2. High-Fidelity UI Captured Screenshots
* **Main Dashboard KPI Screen:** [Dashboard Screenshot](file:///C:/Users/satya/.gemini/antigravity-ide/brain/2c78dca2-ed98-4e27-afa1-524236efc1da/media__1784047435732.png)
* **Results Optimization Steps:** [Results Page Steps](file:///C:/Users/satya/.gemini/antigravity-ide/brain/2c78dca2-ed98-4e27-afa1-524236efc1da/media__1784047537405.png)
* **Financial Cost Comparison Page:** [Compare Matrix](file:///C:/Users/satya/.gemini/antigravity-ide/brain/2c78dca2-ed98-4e27-afa1-524236efc1da/media__1784046683805.png)
