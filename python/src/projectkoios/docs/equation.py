"""Semantic non-inline mathematical equation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from projectkoios.base import DataObjectModel
from projectkoios.docs._compatibility import deprecated_document_surface

if TYPE_CHECKING:
    from projectkoios.docs.equation_rendering_model import (
        EquationRenderingModel,
    )


@deprecated_document_surface(
    replacement="projectkoios.docs.semantic.blocks.display_math.DisplayMath"
)
@dataclass(frozen=True, slots=True)
class Equation(DataObjectModel):
    """Represent one display equation with optional label and visible tag."""

    expression: str
    label: str | None = None
    tag: str | None = None

    def __post_init__(self) -> None:
        if type(self.expression) is not str or not self.expression.strip():
            raise ValueError("expression must be a nonempty string")
        self._validate_optional_text(name="label", value=self.label)
        self._validate_optional_text(name="tag", value=self.tag)

    def to_md(
        self,
        *,
        rendering_model: EquationRenderingModel | None = None,
    ) -> str:
        """Render using the supplied or default Markdown equation model."""
        if rendering_model is None:
            from projectkoios.docs.md.equation_rendering_model import (
                MarkdownEquationRenderingModel,
            )

            rendering_model = MarkdownEquationRenderingModel()
        return rendering_model.render_equation(equation=self)

    def to_tex(
        self,
        *,
        rendering_model: EquationRenderingModel | None = None,
    ) -> str:
        """Render using the supplied or default TeX equation model."""
        if rendering_model is None:
            from projectkoios.docs.latex.equation_rendering_model import (
                LatexEquationRenderingModel,
            )

            rendering_model = LatexEquationRenderingModel()
        return rendering_model.render_equation(equation=self)

    def _validate_optional_text(
        self,
        *,
        name: str,
        value: str | None,
    ) -> None:
        if value is None:
            return
        if type(value) is not str or not value:
            raise ValueError(f"{name} must be a nonempty string or None")
        if "\n" in value or "\r" in value:
            raise ValueError(f"{name} must be a single line")
