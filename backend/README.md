# AI-Powered Tea Packaging Optimization Platform — Backend API

This is the asynchronous FastAPI backend engine for the Tea Packaging Optimization Platform. It implements a multi-stage geometric optimization algorithm to streamline cargo container packaging layouts.

---

## 🛠️ Technology Stack
- **Framework:** FastAPI (Python 3.11+)
- **ORM:** SQLAlchemy 2.0 (Async Engine)
- **Database Migrations:** Alembic
- **Validation:** Pydantic v2
- **Authentication:** JWT Bearer (python-jose & passlib with bcrypt)
- **Math Engine:** NumPy

---

## 📂 Architecture Structure
The project adheres to a clean **Domain-Driven Design (DDD)** directory blueprint:
```text
backend/
├── app/
│   ├── core/           # Configuration settings, Security, Database session lifecycle
│   ├── api/            # Versioned API routes (v1)
│   ├── models/         # SQLAlchemy DB Declarative Base ORM Models
│   ├── schemas/        # Pydantic data validation contracts
│   ├── services/       # Core Mathematical Optimization Engine logic
│   └── main.py         # Application entry point with global CORS and exception handlers
├── tests/              # PyTest configurations & test files
├── alembic.ini         # Database migration configuration
├── requirements.txt    # Application dependencies list
└── .env.example        # Reference environment configuration
```

---

## ⚙️ Local Setup Instructions

### 1. Prerequisites
Ensure you have Python 3.11+ and PostgreSQL installed and running locally.

### 2. Install Dependencies
Initialize your virtual environment and install the required modules:
```bash
# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### 3. Environment Variables Setup
Copy the example environment template and configure your parameters:
```bash
cp .env.example .env
```
Update the `.env` file with your local database username, password, host, port, and security key settings.

### 4. Database Migrations
Generate and apply migrations to build the tables:
```bash
# Generate the initial migration script
alembic revision --autogenerate -m "Initial schema"

# Apply migrations
alembic upgrade head
```

### 5. Running the API Server
Start the development server with hot-reload enabled:
```bash
uvicorn app.main:app --reload
```
The interactive OpenAPI Swagger documentation will be available at:
👉 **[http://localhost:8000/docs](http://localhost:8000/docs)**

---

## 🧪 Running Automated Tests
Run unit and integration test suites using `pytest`:
```bash
pytest tests/ -v
```
Tests automatically spin up an isolated async SQLite engine to run validation suites.
