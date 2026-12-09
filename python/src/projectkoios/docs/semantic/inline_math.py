"""Semantic inline mathematics."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from .math_notation import MathNotation
from .record import SemanticRecord
from .source_reference import SourceReference


@dataclass(frozen=True, slots=True, kw_only=True)
class InlineMath(SemanticRecord):
    """Retain one reviewed inline mathematical expression.

    Attributes
    ----------
    type
        Stable ``inline_math`` wire discriminator.
    expression
        Opaque expression text; core semantic records do not interpret it.
    notation
        Explicit notation used by the opaque expression.
    math_profile_id
        Owner-defined profile governing expression conventions.
    source_references
        Evidence spans supporting the expression.
    """

    JSON_TYPE: ClassVar[str] = "inline_math"

    type: Literal["inline_math"] = "inline_math"

    expression: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 65_536}}
    )
    notation: MathNotation
    math_profile_id: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 512}}
    )
    source_references: tuple[SourceReference, ...] = field(
        default=(),
        metadata={"json_schema": {"maxItems": 256}},
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable inline-math discriminator.

        Returns
        -------
        str
            Exact ``inline_math`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate expression metadata and source-reference types.

        Raises
        ------
        TypeError
            If ``notation`` or a source reference has an unsupported type.
        ValueError
            If a text field is empty, exceeds its bound, or the source tuple
            exceeds its cardinality bound.
        """

        super().__post_init__()
        self._validate_text(
            self.expression,
            name="expression",
            maximum=65_536,
        )
        if type(self.notation) is not MathNotation:
            raise TypeError("notation must be MathNotation")
        self._validate_text(
            self.math_profile_id,
            name="math_profile_id",
            maximum=512,
        )
        self._validate_tuple(
            self.source_references,
            name="source_references",
            maximum=256,
        )
        if any(
            type(reference) is not SourceReference
            for reference in self.source_references
        ):
            raise TypeError(
                "source_references must contain SourceReference values"
            )
