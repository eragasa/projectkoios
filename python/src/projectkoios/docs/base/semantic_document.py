"""Abstract document boundary independent of document semantics."""

from __future__ import annotations

from abc import ABC

from .record import BaseRecord


class BaseSemanticDocument(BaseRecord, ABC):
    """Mark an abstract serializable semantic-document root.

    Notes
    -----
    This marker owns no presentation, extraction, workflow, persistence, or
    publication behavior. Concrete document roots define their represented
    state and schema identity.
    """

    __slots__ = ()
