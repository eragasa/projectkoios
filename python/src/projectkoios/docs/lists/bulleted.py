"""Bulleted document lists without ordinal item meaning."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.docs._compatibility import deprecated_document_surface
from projectkoios.docs.bibliography import Bibliography
from projectkoios.docs.citation_style import CitationStyle
from projectkoios.docs.lists.base import DocumentList


@deprecated_document_surface(
    replacement="projectkoios.docs.semantic.documents.lists.bulleted.BulletedList"
)
@dataclass(frozen=True, slots=True)
class BulletedList(DocumentList):
    """Represent grouped paragraphs without asserted ordinal sequence.

    Notes
    -----
    Item order is stable for deterministic output, but positions do not assert
    rank, dependency, priority, or execution order.
    """

    def to_md(
        self,
        *,
        bibliography: Bibliography | None = None,
        citation_style: CitationStyle = CitationStyle.IEEE,
    ) -> str:
        """Render items with Markdown bullet markers.

        Parameters
        ----------
        bibliography
            Optional bibliography used to resolve inline citations.
        citation_style
            Citation style used for rendered inline citations.

        Returns
        -------
        str
            Bulleted Markdown ending in exactly one newline.
        """

        if not isinstance(citation_style, CitationStyle):
            raise TypeError("citation_style must be CitationStyle")
        rendered: list[str] = []
        for item in self.items:
            paragraph = item.to_md(
                bibliography=bibliography,
                citation_style=citation_style,
            ).removesuffix("\n")
            lines = paragraph.split("\n")
            rendered.append(
                "- " + lines[0] + "".join(f"\n  {line}" for line in lines[1:])
            )
        return "\n".join(rendered) + "\n"

    def to_tex(
        self,
        *,
        bibliography: Bibliography | None = None,
    ) -> str:
        """Render items as one LaTeX ``itemize`` environment.

        Parameters
        ----------
        bibliography
            Optional bibliography used to resolve inline citations.

        Returns
        -------
        str
            LaTeX itemize environment ending in exactly one newline.
        """

        lines: list[str] = [r"\begin{itemize}"]
        for item in self.items:
            paragraph = item.to_tex(
                bibliography=bibliography
            ).removesuffix("\n")
            lines.append(r"\item " + paragraph)
        lines.append(r"\end{itemize}")
        return "\n".join(lines) + "\n"
