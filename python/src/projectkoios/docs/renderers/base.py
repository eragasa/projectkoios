"""Rendering boundary for canonical semantic documents."""

from __future__ import annotations

from abc import ABC, abstractmethod

from projectkoios.docs.semantic.document import SemanticDocument

from .target import DocumentRenderingTarget


class DocumentRenderer[RenderedT](ABC):
    """Derive one presentation without owning semantic composition."""

    __slots__ = ()

    @classmethod
    @abstractmethod
    def rendering_target(cls) -> DocumentRenderingTarget:
        """Return the exact presentation target implemented by this renderer."""

    @abstractmethod
    def render(self, *, document: SemanticDocument) -> RenderedT:
        """Derive one presentation from an authoritative semantic document."""
