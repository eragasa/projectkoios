"""Markdown and MathJax equation rendering model."""

from __future__ import annotations

from projectkoios.docs._compatibility import deprecated_document_surface
from projectkoios.docs.equation import Equation
from projectkoios.docs.equation_rendering_model import (
    EquationRenderingModel,
)


@deprecated_document_surface(
    replacement="projectkoios.docs.renderers.markdown.MarkdownDocumentRenderer"
)
class MarkdownEquationRenderingModel(EquationRenderingModel):
    """Render inline `$...$` and fenced MathJax display equations."""

    __slots__ = ()

    def render_inline(self, *, expression: str) -> str:
        self._validate_inline(expression=expression)
        return f"${expression}$"

    def render_equation(self, *, equation: Equation) -> str:
        lines = ["$$", equation.expression.rstrip()]
        if equation.tag is not None:
            lines.append(f"\\tag{{{equation.tag}}}")
        if equation.label is not None:
            lines.append(f"\\label{{{equation.label}}}")
        lines.append("$$")
        return "\n".join(lines) + "\n"

    def _validate_inline(self, *, expression: str) -> None:
        if type(expression) is not str or not expression:
            raise ValueError("inline expression must be a nonempty string")
        if "\n" in expression or "\r" in expression:
            raise ValueError("inline expression must be a single line")
