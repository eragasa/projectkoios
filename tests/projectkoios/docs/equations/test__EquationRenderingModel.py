"""Class-owned contracts for semantic equation-rendering models.

These routine software-verification tests establish the common rendering-model
interface and inline syntax. They do not verify mathematical correctness.
"""

from __future__ import annotations

from projectkoios.docs.equation_rendering_model import EquationRenderingModel
from projectkoios.docs.latex.equation_rendering_model import (
    LatexEquationRenderingModel,
)
from projectkoios.docs.md.equation_rendering_model import (
    MarkdownEquationRenderingModel,
)


class TestEquationRenderingModel:
    """Own shared Markdown and LaTeX rendering-model evidence."""

    def test__render_inline__supports_dollar_delimited_math(self) -> None:
        """Render one inline expression through both output specializations.

        Exact dollar-delimited strings are the independent syntax oracle.
        Passing does not validate the represented expression mathematically.
        """

        markdown: MarkdownEquationRenderingModel = (
            MarkdownEquationRenderingModel()
        )
        latex: LatexEquationRenderingModel = LatexEquationRenderingModel()

        assert isinstance(markdown, EquationRenderingModel)
        assert isinstance(latex, EquationRenderingModel)
        assert markdown.render_inline(expression="k^2") == "$k^2$"
        assert latex.render_inline(expression="k^2") == "$k^2$"
