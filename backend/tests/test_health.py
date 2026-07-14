"""
Health endpoint smoke test.

Verifies the application starts correctly and responds to /health.
"""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_health_check(client: AsyncClient) -> None:
    """GET /health should return 200 with status=healthy."""
    response = await client.get("/health")

    assert response.status_code == 200

    data = response.json()
    assert data["success"] is True
    assert data["message"] == "Service is fully operational"
    assert data["data"]["status"] == "healthy"
    assert data["data"]["service"] == "Tea Packaging Optimization Platform"
    assert "version" in data["data"]


@pytest.mark.asyncio
async def test_openapi_docs_accessible(client: AsyncClient) -> None:
    """GET /openapi.json should return the OpenAPI schema."""
    response = await client.get("/openapi.json")

    assert response.status_code == 200
    schema = response.json()
    assert schema["info"]["title"] == "Tea Packaging Optimization Platform"
    assert "paths" in schema
