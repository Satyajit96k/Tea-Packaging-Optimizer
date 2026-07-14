"""
Aggregated API v1 router.

Collects all versioned sub-routers from endpoints/ into a single unified router.
"""

from fastapi import APIRouter

from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.comparison import router as comparison_router
from app.api.v1.endpoints.dashboard import router as dashboard_router
from app.api.v1.endpoints.optimization import router as optimization_router
from app.api.v1.endpoints.simulation import router as simulations_router

api_v1_router = APIRouter()

api_v1_router.include_router(auth_router)
api_v1_router.include_router(simulations_router)
api_v1_router.include_router(optimization_router)
api_v1_router.include_router(dashboard_router)
api_v1_router.include_router(comparison_router)
