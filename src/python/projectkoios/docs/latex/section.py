"""LaTeX specialization and rendering of semantic document sections."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.docs.base.bibliography import BaseBibliography
from projectkoios.docs.equation import Equation
from projectkoios.docs.latex.text import text_with_inline_equations_to_tex
from projectkoios.docs.paragraph import Paragraph
from projectkoios.docs.section import Section

_LATEX_SECTION_COMMANDS = (
    "section",
    "subsection",
    "subsubsection",
    "paragraph",
    "subparagraph",
)


@dataclass(frozen=True, slots=True, kw_only=True)
class TexSection(Section):
    """Represent a semantic section specialized for LaTeX output.

    Parameters
    ----------
    title
        Human-readable section title inherited from :class:`Section`.
    content
        Ordered semantic blocks inherited from :class:`Section`. Nested
        ``Section`` values become LaTeX subsections according to their depth.
    section_level
        Zero-based LaTeX sectioning level. Levels deeper than
        ``\\subparagraph`` retain ``\\subparagraph`` as the command while
        preserving semantic nesting.

    Notes
    -----
    A bibliography is supplied only when rendering because citation resolution
    is not semantic section state.
    """

    section_level: int = 0

    def __post_init__(self) -> None:
        """Validate inherited semantics and LaTeX-specific state.

        Raises
        ------
        ValueError
            ``section_level`` is not a nonnegative built-in integer.
        """
        Section.__post_init__(self)
        if type(self.section_level) is not int or self.section_level < 0:
            raise ValueError("section_level must be a nonnegative integer")

    def render(
        self,
        *,
        bibliography: BaseBibliography | None = None,
    ) -> str:
        """Render this section tree as deterministic LaTeX text.

        Parameters
        ----------
        bibliography
            Bibliography used to render BibTeX-backed citation commands. It
            may be ``None`` only when the section tree has no citations.

        Returns
        -------
        str
            LaTeX text ending in exactly one newline.

        Raises
        ------
        ValueError
            An inline citation is present but no bibliography was supplied.
        TypeError
            A paragraph or bibliography implementation violates its semantic
            rendering contract.
        """
        return self._render(
            section=self,
            section_level=self.section_level,
            bibliography=bibliography,
        )

    def _render(
        self,
        *,
        section: Section,
        section_level: int,
        bibliography: BaseBibliography | None,
    ) -> str:
        command = _LATEX_SECTION_COMMANDS[
            min(section_level, len(_LATEX_SECTION_COMMANDS) - 1)
        ]
        title = text_with_inline_equations_to_tex(section.title.strip())
        blocks = [f"\\{command}{{{title}}}"]
        for item in section.content:
            if isinstance(item, Section):
                blocks.append(
                    self._render(
                        section=item,
                        section_level=section_level + 1,
                        bibliography=bibliography,
                    ).rstrip()
                )
            elif isinstance(item, Paragraph):
                blocks.append(item.to_tex(bibliography=bibliography).rstrip())
            else:
                assert isinstance(item, Equation)
                blocks.append(item.to_tex().rstrip())
        return "\n\n".join(blocks) + "\n"
