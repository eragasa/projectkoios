"""Portable semantic paragraph boundary."""

from __future__ import annotations

from abc import ABC, abstractmethod

from projectkoios.base import DataObjectModel
from projectkoios.docs.base.bibliography import BaseBibliography
from projectkoios.docs.base.inline_citation import BaseInlineCitation
from projectkoios.docs.citation_style import CitationStyle

type BaseParagraphPart = str | BaseInlineCitation


class BaseParagraph(DataObjectModel, ABC):
    """Define ordered prose, inline equations, and inline citations."""

    __slots__ = ()

    parts: tuple[BaseParagraphPart, ...]

    @abstractmethod
    def to_md(
        self,
        *,
        bibliography: BaseBibliography | None,
        citation_style: CitationStyle,
    ) -> str:
        """Return a deterministic Markdown paragraph."""

    @abstractmethod
    def to_tex(
        self,
        *,
        bibliography: BaseBibliography | None,
    ) -> str:
        """Return LaTeX prose with BibTeX-backed citation commands."""
