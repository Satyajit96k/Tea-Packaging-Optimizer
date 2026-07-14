"""
Tea Packaging Optimization Platform — Application Entry Point.

Initializes the FastAPI application with:
- Loguru configuration
- CORS middleware
- Centralized exception handlers (aligned with ErrorHandling.md)
- API v1 router mounting
- Standard success envelope health check
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, status
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.api.v1.router import api_v1_router
from app.core.config import settings
from app.core.logging import setup_logging
from app.exceptions.handlers import (
    general_exception_handler,
    http_exception_handler,
    validation_exception_handler,
)
from app.utils.response import wrap_success


# ---------------------------------------------------------------------------
# Application Lifespan (startup / shutdown hooks)
# ---------------------------------------------------------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application startup and shutdown lifecycle."""
    # Initialize Loguru
    setup_logging(log_level="INFO" if not settings.DEBUG else "DEBUG")
    
    yield
    # Dispose connection pools on shutdown
    from app.database.session import engine
    await engine.dispose()


# ---------------------------------------------------------------------------
# FastAPI Application
# ---------------------------------------------------------------------------
app = FastAPI(
    title=settings.PROJECT_NAME,
    description=(
        "AI-Powered Tea Packaging Optimization Platform — "
        "Multi-stage geometric optimization across Packages, Cartons, "
        "Pallets, and Shipping Containers with cost-benefit analysis."
    ),
    version="0.1.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)


# ---------------------------------------------------------------------------
# Middleware
# ---------------------------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------------------------
# Global Exception Handlers
# ---------------------------------------------------------------------------
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(Exception, general_exception_handler)


# ---------------------------------------------------------------------------
# Router Mounting
# ---------------------------------------------------------------------------
app.include_router(api_v1_router, prefix=settings.API_V1_STR)


# ---------------------------------------------------------------------------
# Health Check
# ---------------------------------------------------------------------------
@app.get(
    "/health",
    status_code=status.HTTP_200_OK,
    tags=["Health"],
    summary="Application health check",
)
async def health_check():
    """Return application health status wrapped in success envelope."""
    return wrap_success(
        data={
            "status": "healthy",
            "service": settings.PROJECT_NAME,
            "version": "0.1.0",
        },
        message="Service is fully operational",
    )
