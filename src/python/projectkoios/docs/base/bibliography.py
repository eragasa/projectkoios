"""Portable semantic bibliography boundary."""

from __future__ import annotations

from abc import ABC, abstractmethod

from projectkoios.base import DataObjectModel
from projectkoios.docs.base.bibliography_entry import BaseBibliographyEntry
from projectkoios.docs.base.inline_citation import BaseInlineCitation
from projectkoios.docs.citation_style import CitationStyle


class BaseBibliography(DataObjectModel, ABC):
    """Define deterministic bibliography and inline-citation projections."""

    __slots__ = ()

    entries: tuple[BaseBibliographyEntry, ...]

    @abstractmethod
    def render_inline_citation(
        self,
        *,
        citation: BaseInlineCitation,
        style: CitationStyle,
    ) -> str:
        """Render one Markdown/web citation in the selected style."""

    @abstractmethod
    def render_tex_citation(
        self,
        *,
        citation: BaseInlineCitation,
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
