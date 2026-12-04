"""LaTeX equation rendering model."""

from __future__ import annotations

from projectkoios.docs.base.equation import BaseEquation
from projectkoios.docs.base.equation_rendering_model import (
    BaseEquationRenderingModel,
)


class LatexEquationRenderingModel(BaseEquationRenderingModel):
    """Render inline math and equation environments as LaTeX."""

    __slots__ = ()

    def render_inline(self, *, expression: str) -> str:
        self._validate_inline(expression=expression)
        return f"${expression}$"

    def render_equation(self, *, equation: BaseEquation) -> str:
        lines = ["\\begin{equation}", equation.expression.rstrip()]
        if equation.tag is not None:
            lines.append(f"\\tag{{{equation.tag}}}")
        if equation.label is not None:
            lines.append(f"\\label{{{equation.label}}}")
        lines.append("\\end{equation}")
        return "\n".join(lines) + "\n"

    @staticmethod
    def _validate_inline(*, expression: str) -> None:
        if type(expression) is not str or not expression:
            raise ValueError("inline expression must be a nonempty string")
        if "\n" in expression or "\r" in expression:
            raise ValueError("inline expression must be a single line")
