"""Format-neutral recursive semantic document section."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from projectkoios.docs.base.section import BaseSection
from projectkoios.docs.equation import Equation
from projectkoios.docs.inline_math import inline_equation_parts
from projectkoios.docs.paragraph import Paragraph

if TYPE_CHECKING:
    from projectkoios.docs.latex.section import TexSection
    from projectkoios.docs.md.section import MarkdownSection

type SectionContent = Section | Paragraph | Equation


@dataclass(frozen=True, slots=True)
class Section(BaseSection):
    """Represent a titled ordered tree of semantic document blocks.

    Parameters
    ----------
    title
        Human-readable title. Inline equations may appear using balanced
        ``$...$`` delimiters.
    content
        Ordered semantic blocks. A nested ``Section`` is a subsection at the
        next rendering depth; ``Paragraph`` represents prose and inline
        citations; ``Equation`` represents display mathematics.

    Notes
    -----
    ``Section`` contains no Markdown or LaTeX state. Format-specific
    specializations are produced by :meth:`to_md` and :meth:`to_tex`.
    """

    title: str
    content: tuple[SectionContent, ...] = ()

    def __post_init__(self) -> None:
        """Validate semantic title and content invariants.

        Raises
        ------
        TypeError
            ``content`` is not a built-in tuple or contains an unsupported
            semantic block.
        ValueError
            ``title`` is empty or contains malformed inline-equation syntax.
        """
        if type(self.title) is not str or not self.title.strip():
            raise ValueError("section title must be a nonempty string")
        inline_equation_parts(self.title)
        if type(self.content) is not tuple:
            raise TypeError("section content must be a built-in tuple")
        if not all(
            isinstance(item, (Section, Paragraph, Equation))
            for item in self.content
        ):
            raise TypeError(
                "section content must contain Section, Paragraph, or Equation"
            )

    def to_md(self, *, heading_level: int = 2) -> MarkdownSection:
        """Create a Markdown-specialized copy of this section.

        Parameters
        ----------
        heading_level
            Markdown heading level assigned to this section. Nested sections
            increment the level during rendering.

        Returns
        -------
        MarkdownSection
            Immutable Markdown specialization retaining the same semantic
            title and ordered content.

        Raises
        ------
        ValueError
            ``heading_level`` is not a positive built-in integer.
        """
        from projectkoios.docs.md.section import MarkdownSection

        return MarkdownSection(
            content=self.content,
            heading_level=heading_level,
            title=self.title,
        )

    def to_tex(self, *, section_level: int = 0) -> TexSection:
        """Create a LaTeX-specialized copy of this section.

        Parameters
        ----------
        section_level
            Zero-based LaTeX sectioning level assigned to this section.
            Nested sections increment the level during rendering.

        Returns
        -------
        TexSection
            Immutable LaTeX specialization retaining the same semantic title
            and ordered content.

        Raises
        ------
        ValueError
            ``section_level`` is not a nonnegative built-in integer.
        """
        from projectkoios.docs.latex.section import TexSection

        return TexSection(
            content=self.content,
            section_level=section_level,
            title=self.title,
        )
