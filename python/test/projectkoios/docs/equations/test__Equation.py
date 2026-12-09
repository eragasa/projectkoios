"""Class-owned contracts for semantic display ``Equation`` values.

These routine software-verification tests establish immutable display-equation
state and distinct Markdown and LaTeX outputs. They do not verify the equation's
mathematical or scientific validity.
"""

from __future__ import annotations

from projectkoios.base import DataObjectModel
from projectkoios.docs.equation import Equation


class TestEquation:
    """Own display-equation state and output delegation evidence."""

    def test__rendering__uses_distinct_markdown_and_tex_models(self) -> None:
        """Preserve expression, label, and visible tag in both outputs.

        Exact maintained strings are the independent syntax oracle. Passing
        establishes deterministic rendering, not the truth of the represented
        equation or compatibility with every TeX engine.
        """

        equation: Equation = Equation(
            expression=r"E = mc^2",
            label="eq:energy",
            tag="1",
        )

        assert isinstance(equation, DataObjectModel)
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
