"""Markdown specialization and rendering of semantic document sections."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.docs._compatibility import deprecated_document_surface
from projectkoios.docs.bibliography import Bibliography
from projectkoios.docs.citation_style import CitationStyle
from projectkoios.docs.code import CodeBlock
from projectkoios.docs.diagrams import MermaidDiagram
from projectkoios.docs.equation import Equation
from projectkoios.docs.lists.bulleted import BulletedList
from projectkoios.docs.lists.numbered import NumberedList
from projectkoios.docs.paragraph import Paragraph
from projectkoios.docs.section import DocumentSection
from projectkoios.docs.tables import Table


@deprecated_document_surface(
    replacement="projectkoios.docs.renderers.markdown.MarkdownDocumentRenderer"
)
@dataclass(frozen=True, slots=True, kw_only=True)
class MarkdownSection(DocumentSection):
    """Represent a semantic section specialized for Markdown output.

    Parameters
    ----------
    title
        Human-readable section title inherited from
        :class:`DocumentSection`.
    content
        Ordered semantic blocks inherited from :class:`DocumentSection`.
        Nested ``DocumentSection`` values become subsections according to
        their depth.
    heading_level
        Markdown heading level assigned to this section. Nested sections
        increment the level, with rendered headings capped at level six.

    Notes
    -----
    Citation style and bibliography data are rendering concerns. They are
    supplied to :meth:`render` rather than stored as semantic section state.
    """

    heading_level: int = 2

    def __post_init__(self) -> None:
        """Validate inherited semantics and Markdown-specific state.

        Raises
        ------
        ValueError
            ``heading_level`` is not a positive built-in integer.
        """
        DocumentSection.__post_init__(self)
        if type(self.heading_level) is not int or self.heading_level < 1:
            raise ValueError("heading_level must be a positive integer")

    def render(
        self,
        *,
        bibliography: Bibliography | None = None,
        citation_style: CitationStyle = CitationStyle.IEEE,
    ) -> str:
        """Render this section tree as deterministic Markdown text.

        Parameters
        ----------
        bibliography
            Bibliography used to resolve semantic inline citations. It may be
            ``None`` only when the section tree contains no inline citations.
        citation_style
            Human-readable citation style used for Markdown and website
            output.

        Returns
        -------
        str
            Markdown text ending in exactly one newline.

        Raises
        ------
        ValueError
            An inline citation is present but no bibliography was supplied.
        TypeError
            A paragraph or bibliography implementation violates its semantic
            rendering contract.
        """
        if not isinstance(citation_style, CitationStyle):
            raise TypeError("citation_style must be CitationStyle")
        return self._render(
            section=self,
            heading_level=self.heading_level,
            bibliography=bibliography,
            citation_style=citation_style,
        )

    def _render(
        self,
        *,
        section: DocumentSection,
        heading_level: int,
        bibliography: Bibliography | None,
        citation_style: CitationStyle,
    ) -> str:
        heading = "#" * min(heading_level, 6)
        blocks = [f"{heading} {section.title.strip()}"]
        for item in section.content:
            if isinstance(item, DocumentSection):
                blocks.append(
                    self._render(
                        section=item,
                        heading_level=heading_level + 1,
                        bibliography=bibliography,
                        citation_style=citation_style,
                    ).rstrip()
                )
            elif isinstance(item, Paragraph):
                blocks.append(
                    item.to_md(
                        bibliography=bibliography,
                        citation_style=citation_style,
                    ).rstrip()
                )
            elif isinstance(item, Equation):
                blocks.append(item.to_md().rstrip())
            elif isinstance(item, BulletedList | NumberedList):
                blocks.append(
                    item.to_md(
                        bibliography=bibliography,
                        citation_style=citation_style,
                    ).rstrip()
                )
            elif isinstance(item, Table):
                blocks.append(item.to_md().rstrip())
            elif isinstance(item, CodeBlock | MermaidDiagram):
                blocks.append(item.to_md().rstrip())
            else:
                raise TypeError("unsupported document section content")
        return "\n\n".join(blocks) + "\n"
