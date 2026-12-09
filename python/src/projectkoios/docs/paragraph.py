"""Semantic paragraph with style-independent inline citations."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.base import DataObjectModel
from projectkoios.docs._compatibility import deprecated_document_surface
from projectkoios.docs.bibliography import Bibliography
from projectkoios.docs.citation_style import CitationStyle
from projectkoios.docs.inline_citation import InlineCitation
from projectkoios.docs.inline_math import inline_equation_parts
from projectkoios.docs.latex.text import text_with_inline_equations_to_tex

type ParagraphPart = str | InlineCitation


@deprecated_document_surface(
    replacement="projectkoios.docs.semantic.blocks.paragraph.Paragraph"
)
@dataclass(frozen=True, slots=True)
class Paragraph(DataObjectModel):
    """Preserve ordered prose and inline citation semantics."""

    parts: tuple[ParagraphPart, ...]

    def __post_init__(self) -> None:
        if type(self.parts) is not tuple or not self.parts:
            raise ValueError(
                "paragraph parts must be a nonempty built-in tuple"
            )
        for part in self.parts:
            if isinstance(part, str):
                if not part:
                    raise ValueError("paragraph text parts must not be empty")
                inline_equation_parts(part)
            elif not isinstance(part, InlineCitation):
                raise TypeError(
                    "paragraph parts must contain str or InlineCitation"
                )

    def to_md(
        self,
        *,
        bibliography: Bibliography | None,
        citation_style: CitationStyle,
    ) -> str:
        """Render prose, `$...$` equations, and Markdown/web citations."""
        rendered: list[str] = []
        for part in self.parts:
            if isinstance(part, str):
                rendered.append(part)
            else:
                rendered.append(
                    self._bibliography(
                        bibliography=bibliography
                    ).render_inline_citation(
                        citation=part,
                        style=citation_style,
                    )
                )
        return "".join(rendered) + "\n"

    def to_tex(
        self,
        *,
        bibliography: Bibliography | None,
    ) -> str:
        """Render LaTeX prose with BibTeX-backed citation commands."""
        rendered: list[str] = []
        for part in self.parts:
            if isinstance(part, str):
                rendered.append(text_with_inline_equations_to_tex(part))
            else:
                rendered.append(
                    self._bibliography(
                        bibliography=bibliography
                    ).render_tex_citation(
                        citation=part,
                    )
                )
        return "".join(rendered) + "\n"

    def _bibliography(
        self,
        *,
        bibliography: Bibliography | None,
    ) -> Bibliography:
        if bibliography is None:
            raise ValueError(
                "a bibliography is required to render inline citations"
            )
        return bibliography
