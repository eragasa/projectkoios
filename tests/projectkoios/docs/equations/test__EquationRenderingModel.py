"""Contracts for semantic equation rendering models."""

from __future__ import annotations

from projectkoios.docs.base.equation import BaseEquation
from projectkoios.docs.base.equation_rendering_model import (
    BaseEquationRenderingModel,
)
from projectkoios.docs.equation import Equation
from projectkoios.docs.latex.equation_rendering_model import (
    LatexEquationRenderingModel,
)
from projectkoios.docs.md.equation_rendering_model import (
    MarkdownEquationRenderingModel,
)


def test__Equation__uses_distinct_markdown_and_tex_rendering_models() -> None:
    equation = Equation(
        expression=r"E = mc^2",
        label="eq:energy",
        tag="1",
    )

    assert isinstance(equation, BaseEquation)
    assert equation.to_md() == (
        "$$\nE = mc^2\n\\tag{1}\n\\label{eq:energy}\n$$\n"
    )
    assert equation.to_tex() == (
        "\\begin{equation}\n"
        "E = mc^2\n"
        "\\tag{1}\n"
        "\\label{eq:energy}\n"
        "\\end{equation}\n"
    )


def test__EquationRenderingModel__renders_inline_dollar_math() -> None:
    markdown = MarkdownEquationRenderingModel()
    latex = LatexEquationRenderingModel()

    assert isinstance(markdown, BaseEquationRenderingModel)
    assert isinstance(latex, BaseEquationRenderingModel)
    assert markdown.render_inline(expression="k^2") == "$k^2$"
    assert latex.render_inline(expression="k^2") == "$k^2$"
