"""Abstract document boundary independent of document semantics."""

from __future__ import annotations

from abc import ABC

from .record import BaseRecord


class BaseSemanticDocument(BaseRecord, ABC):
    """Mark an abstract serializable document root."""

    __slots__ = ()
