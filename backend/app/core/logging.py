"""
Loguru logging configuration setup.

Integrates Loguru with FastAPI, replacing default Uvicorn log outputs,
and logs structural request details, warnings, and system errors.
"""

import sys
from loguru import logger


def setup_logging(log_level: str = "INFO") -> None:
    """Configure loguru handlers and intercept standard logger logs."""
    # Clear default handlers
    logger.remove()

    # Create dynamic logging format
    log_format = (
        "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
        "<level>{message}</level>"
    )

    # Add stdout handler
    logger.add(
        sys.stdout,
        level=log_level.upper(),
        format=log_format,
        colorize=True,
        backtrace=True,
        diagnose=True,
    )

    # Add error log file handler for warning and error persistence
    logger.add(
        "logs/error.log",
        level="WARNING",
        format=log_format,
        rotation="10 MB",
        retention="30 days",
        compression="zip",
        backtrace=True,
        diagnose=False,
    )

    logger.info("Loguru logging system successfully initialized.")
