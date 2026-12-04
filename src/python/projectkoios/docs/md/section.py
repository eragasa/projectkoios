"""Markdown specialization and rendering of semantic document sections."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.docs.base.bibliography import BaseBibliography
from projectkoios.docs.citation_style import CitationStyle
from projectkoios.docs.equation import Equation
from projectkoios.docs.paragraph import Paragraph
from projectkoios.docs.section import Section


@dataclass(frozen=True, slots=True, kw_only=True)
class MarkdownSection(Section):
    """Represent a semantic section specialized for Markdown output.

    Parameters
    ----------
    title
        Human-readable section title inherited from :class:`Section`.
    content
        Ordered semantic blocks inherited from :class:`Section`. Nested
        ``Section`` values become subsections according to their depth.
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
        Section.__post_init__(self)
        if type(self.heading_level) is not int or self.heading_level < 1:
            raise ValueError("heading_level must be a positive integer")

    def render(
        self,
        *,
        bibliography: BaseBibliography | None = None,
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
        section: Section,
        heading_level: int,
        bibliography: BaseBibliography | None,
        citation_style: CitationStyle,
    ) -> str:
        heading = "#" * min(heading_level, 6)
        blocks = [f"{heading} {section.title.strip()}"]
        for item in section.content:
            if isinstance(item, Section):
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
            else:
                assert isinstance(item, Equation)
                blocks.append(item.to_md().rstrip())
        return "\n\n".join(blocks) + "\n"
