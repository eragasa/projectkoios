"""Portable semantic bibliography boundary."""

from __future__ import annotations

from abc import ABC, abstractmethod

from projectkoios.base import DataObjectModel
from projectkoios.docs._compatibility import deprecated_document_surface
from projectkoios.docs.bibliography_entry import BibliographyEntry
from projectkoios.docs.citation_style import CitationStyle
from projectkoios.docs.inline_citation import InlineCitation


@deprecated_document_surface(
    replacement="projectkoios.docs.semantic.bibliographies.bibliography.Bibliography"
)
class Bibliography(DataObjectModel, ABC):
    """Define deterministic bibliography and inline-citation rendering."""

    __slots__ = ()

    entries: tuple[BibliographyEntry, ...]

    @abstractmethod
    def render_inline_citation(
        self,
        *,
        citation: InlineCitation,
        style: CitationStyle,
    ) -> str:
        """Render one Markdown/web citation in the selected style."""

    @abstractmethod
    def render_tex_citation(
        self,
        *,
        citation: InlineCitation,
    ) -> str:
        """Render one TeX citation command bound to BibTeX keys."""

    @abstractmethod
    def to_bib(self) -> str:
        """Return a deterministic BibTeX bibliography."""

    @abstractmethod
    def to_IEEE(self) -> str:
        """Return a deterministic IEEE bibliography for Markdown or web."""

    @abstractmethod
    def to_MLA(self) -> str:
        """Return a deterministic MLA bibliography for Markdown or web."""
