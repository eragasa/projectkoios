"""Numbered document lists with explicit ordinal item meaning."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.docs._compatibility import deprecated_document_surface
from projectkoios.docs.bibliography import Bibliography
from projectkoios.docs.citation_style import CitationStyle
from projectkoios.docs.lists.base import DocumentList


@deprecated_document_surface(
    replacement="projectkoios.docs.semantic.documents.lists.numbered.NumberedList"
)
@dataclass(frozen=True, slots=True)
class NumberedList(DocumentList):
    """Represent paragraphs as an explicitly ordinal semantic sequence.

    Notes
    -----
    Ordinal position is part of document meaning. It does not independently
    imply workflow dependency, execution authority, or scheduling semantics.
    """

    def to_md(
        self,
        *,
        bibliography: Bibliography | None = None,
        citation_style: CitationStyle = CitationStyle.IEEE,
    ) -> str:
        """Render items with deterministic numbered Markdown markers.

        Parameters
        ----------
        bibliography
            Optional bibliography used to resolve inline citations.
        citation_style
            Citation style used for rendered inline citations.

        Returns
        -------
        str
            Numbered Markdown ending in exactly one newline.
        """

        if not isinstance(citation_style, CitationStyle):
            raise TypeError("citation_style must be CitationStyle")
        rendered: list[str] = []
        for index, item in enumerate(self.items, start=1):
            paragraph = item.to_md(
                bibliography=bibliography,
                citation_style=citation_style,
            ).removesuffix("\n")
            lines = paragraph.split("\n")
            rendered.append(
                f"{index}. {lines[0]}"
                + "".join(f"\n   {line}" for line in lines[1:])
            )
        return "\n".join(rendered) + "\n"

    def to_tex(
        self,
        *,
        bibliography: Bibliography | None = None,
    ) -> str:
        """Render items as one LaTeX ``enumerate`` environment.

        Parameters
        ----------
        bibliography
            Optional bibliography used to resolve inline citations.

        Returns
        -------
        str
            LaTeX enumerate environment ending in exactly one newline.
        """

        lines: list[str] = [r"\begin{enumerate}"]
        for item in self.items:
            paragraph = item.to_tex(
                bibliography=bibliography
            ).removesuffix("\n")
            lines.append(r"\item " + paragraph)
        lines.append(r"\end{enumerate}")
        return "\n".join(lines) + "\n"
