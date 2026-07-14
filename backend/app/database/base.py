"""
SQLAlchemy Declarative Base.

Shared base class for all application ORM models.
"""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Declarative Base class for SQLAlchemy ORM mapping."""

    pass
