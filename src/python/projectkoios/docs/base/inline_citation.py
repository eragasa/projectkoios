"""Portable style-independent inline-citation boundary."""

from __future__ import annotations

from abc import ABC

from projectkoios.base import DataObjectModel


class BaseInlineCitation(DataObjectModel, ABC):
    """Define bibliography identities and an optional source locator."""

    __slots__ = ()

    citation_keys: tuple[str, ...]
    locator: str | None
