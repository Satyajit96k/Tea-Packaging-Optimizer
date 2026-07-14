# API Request & Response Contracts

This document outlines the JSON request payloads and standardized success/error response structures for the platform's API endpoints.

---

## 🟢 Success Wrapper Format

Every successful API request returns a JSON response containing a status flag, user-facing summary message, and payload data:
```json
{
  "success": true,
  "message": "Resource created successfully",
  "data": {}
}
```

---

## 🔴 Error Wrapper Format

Every failed request returns a standardized error response:
```json
{
  "success": false,
  "message": "Validation failed",
  "errors": [
    "body.tea_density: Density must be positive"
  ],
  "requestId": "550e8400-e29b-41d4-a716-446655440000",
  "timestamp": "2026-07-14T06:40:00Z"
}
```

---

## 📨 Core Endpoint Mappings

### 1. Create Simulation
- **Endpoint:** `POST /api/v1/simulations`
- **Request Payload:**
  ```json
  {
    "tea_density": 0.52,
    "package_weight": 250.0,
    "shipment_quantity": 10000,
    "package_shape": "rectangular",
    "packaging_material": "foil_pouch"
  }
  ```
- **Response:**
  ```json
  {
    "success": true,
    "message": "Simulation created successfully",
    "data": {
      "id": "e7b480fb-e783-4b4a-bbc5-83d818cf8302",
      "status": "completed"
    }
  }
  ```

### 2. Get Simulation Details
- **Endpoint:** `GET /api/v1/simulations/{id}`
- **Response:**
  ```json
  {
    "success": true,
    "message": "Simulation details retrieved successfully",
    "data": {
      "id": "uuid",
      "tea_density": 0.52,
      "package_weight": 250.0,
      "shipment_quantity": 10000,
      "package_shape": "rectangular",
      "packaging_material": "foil_pouch",
      "created_at": "2026-07-14T06:33:00Z",
      "results": [
        {
          "package_length": 120.0,
          "package_width": 80.0,
          "package_height": 50.0,
          "fill_ratio": 94.5,
          "carton_length": 400.0,
          "carton_width": 300.0,
          "carton_height": 200.0,
          "units_per_carton": 24,
          "cartons_per_pallet": 64,
          "pallet_height": 1750.0,
          "container_type": "20GP",
          "container_utilization": 92.1,
          "total_cost": 6700.0,
          "total_savings": 1450.0,
          "is_recommended": true
        }
      ]
    }
  }
  ```

### 3. Fetch Dashboard Summary
- **Endpoint:** `GET /api/v1/dashboard`
- **Response:**
  ```json
  {
    "success": true,
    "message": "Dashboard analytics summary successfully loaded",
    "data": {
      "total_simulations": 12,
      "total_savings": 5250.0,
      "avg_utilization": 94.2,
      "recent_runs": []
    }
  }
  ```
