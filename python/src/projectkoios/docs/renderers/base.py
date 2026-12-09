"""Rendering boundary for canonical semantic documents."""

from __future__ import annotations

from abc import ABC, abstractmethod

from projectkoios.docs.semantic.documents.document import SemanticDocument

from .type import DocumentRendererType


class DocumentRenderer[RenderedT](ABC):
    """Derive one presentation without owning semantic composition."""

    __slots__ = ()

    @classmethod
    @abstractmethod
    def renderer_type(cls) -> DocumentRendererType:
        """Return the exact rendering target implemented by this renderer."""

    @abstractmethod
    def render(self, *, document: SemanticDocument) -> RenderedT:
        """Derive one presentation from an authoritative semantic document."""
