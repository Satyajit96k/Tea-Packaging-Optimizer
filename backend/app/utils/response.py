"""
JSON response wrapper utility.

Formats success results into consistent payload outputs.
"""

from typing import Any
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder


def wrap_success(
    data: Any = None,
    message: str = "Request completed successfully",
    status_code: int = 200,
) -> JSONResponse:
    """Wrap success responses in the standard enterprise schema structure."""
    return JSONResponse(
        status_code=status_code,
        content=jsonable_encoder({
            "success": True,
            "message": message,
            "data": data if data is not None else {},
        }),
    )
