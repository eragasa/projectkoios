"""Rendering boundary for canonical semantic documents."""

from __future__ import annotations

from abc import ABC, abstractmethod

from projectkoios.docs.semantic.document import SemanticDocument
from projectkoios.docs.semantic.document_v2 import SemanticDocumentV2

from .target import DocumentRenderingTarget

type RenderableSemanticDocument = SemanticDocument | SemanticDocumentV2


class DocumentRenderer[RenderedT](ABC):
    """Derive one presentation without owning semantic composition.

    Notes
    -----
    Implementations consume authoritative :class:`SemanticDocument` or
    :class:`SemanticDocumentV2` values. They do not mutate semantic state or
    acquire extraction, workflow,
    persistence, acceptance, publication, or external-effect authority.
    """

    __slots__ = ()

    @classmethod
    @abstractmethod
    def rendering_target(cls) -> DocumentRenderingTarget:
        """Return the exact presentation target implemented by this renderer.

        Returns
        -------
        DocumentRenderingTarget
            Closed presentation target owned by the concrete renderer.
        """

    @abstractmethod
    def render(self, *, document: RenderableSemanticDocument) -> RenderedT:
        """Derive one presentation from an authoritative semantic document.

        Parameters
        ----------
        document
            Authoritative semantic document or valid specialization.

        Returns
        -------
        RenderedT
            Renderer-specific presentation value.

        Raises
        ------
        TypeError
            If the document or a closed semantic member has an unsupported
            runtime type.
        ValueError
            If represented state cannot be expressed safely in the target.
        """
