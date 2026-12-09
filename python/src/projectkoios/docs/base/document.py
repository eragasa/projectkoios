"""Portable semantic document boundary for Project Koios."""

from __future__ import annotations

from abc import ABC, abstractmethod

from projectkoios.docs._compatibility import deprecated_document_surface
from projectkoios.docs.base.semantic_document import BaseSemanticDocument
from projectkoios.docs.bibliography import Bibliography
from projectkoios.docs.section import DocumentSection


@deprecated_document_surface(
    replacement=(
        "projectkoios.docs.base.semantic_document.BaseSemanticDocument and "
        "projectkoios.docs.semantic.documents.document.SemanticDocument"
    )
)
class BaseDocument[SectionT: DocumentSection](BaseSemanticDocument, ABC):
    """Define complete semantic state and deterministic document rendering.

    Attributes
    ----------
    document_id
        Stable semantic document identity.
    title
        Human-readable document title.
    author
        Optional human-readable document author.
    sections
        Ordered optional top-level semantic sections specialized by the
        concrete document family.
    bibliography
        Optional semantic bibliography used to resolve inline citations and
        produce bibliography renderings.

    Notes
    -----
    Implementations own semantic rendering but do not own filesystem access.
    Encoding and persistence remain separate operation responsibilities.
    """

    __slots__ = ()

    document_id: str
    title: str
    author: str | None
    sections: tuple[SectionT, ...]
    bibliography: Bibliography | None

    @abstractmethod
    def to_md(self) -> str:
        """Render the complete document as Markdown text.

        Returns
        -------
        str
            Deterministic Markdown ending in exactly one newline.
        """

    @abstractmethod
    def to_tex(self) -> str:
        """Render the complete document as LaTeX text.

        Returns
        -------
        str
            Deterministic LaTeX ending in exactly one newline.
        """
