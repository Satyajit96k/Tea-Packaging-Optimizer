"""
FastAPI Global Exception Handlers.

Maps system exceptions and validation errors to custom structured JSON responses.
"""

import uuid
from datetime import datetime, timezone

from fastapi import Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from loguru import logger


def make_error_response(
    status_code: int, message: str, errors: list[str]
) -> JSONResponse:
    """Format standard error payload structure."""
    request_id = str(uuid.uuid4())
    timestamp = datetime.now(timezone.utc).isoformat()

    logger.error(
        f"API Error - RequestId: {request_id} | Status: {status_code} | "
        f"Message: {message} | Errors: {errors}"
    )

    return JSONResponse(
        status_code=status_code,
        content={
            "success": False,
            "message": message,
            "errors": errors,
            "requestId": request_id,
            "timestamp": timestamp,
        },
    )


async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    """Handle 422 validation errors (e.g. invalid query params, body inputs)."""
    errors_list = [f"{'.'.join(str(p) for p in err['loc'])}: {err['msg']}" for err in exc.errors()]
    return make_error_response(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        message="Validation failed",
        errors=errors_list,
    )


async def http_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handle standard HTTP exceptions."""
    status_code = getattr(exc, "status_code", status.HTTP_500_INTERNAL_SERVER_ERROR)
    detail = getattr(exc, "detail", str(exc))
    return make_error_response(
        status_code=status_code,
        message="Request failed",
        errors=[detail],
    )


async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Fallback handler for unhandled 500 runtime exceptions."""
    logger.exception("Unhandled runtime error encountered")
    return make_error_response(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        message="An unexpected server error occurred",
        errors=[str(exc)],
    )
