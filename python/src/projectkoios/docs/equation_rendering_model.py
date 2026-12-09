"""Portable rendering boundary for inline and display equations."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from projectkoios.docs.equation import Equation


class EquationRenderingModel(ABC):
    """Render mathematical semantics for one output model."""

    __slots__ = ()

    @abstractmethod
    def render_inline(self, *, expression: str) -> str:
        """Render one nonempty single-line inline expression."""

    @abstractmethod
    def render_equation(self, *, equation: Equation) -> str:
        """Render one display equation including its label and tag."""
