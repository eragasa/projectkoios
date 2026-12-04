"""Portable semantic equation boundary."""

from __future__ import annotations

from abc import ABC, abstractmethod

from projectkoios.base import DataObjectModel


class BaseEquation(DataObjectModel, ABC):
    """Define semantic state and projections for a display equation."""

    __slots__ = ()

    expression: str
    label: str | None
    tag: str | None

    @abstractmethod
    def to_md(self) -> str:
        """Return a deterministic Markdown display-equation projection."""

    @abstractmethod
    def to_tex(self) -> str:
        """Return a deterministic LaTeX display-equation projection."""
