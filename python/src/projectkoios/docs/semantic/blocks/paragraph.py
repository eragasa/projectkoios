"""Semantic paragraph with typed inline content."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from ..citation import Citation
from ..inline_math import InlineMath
from ..record import SemanticRecord
from ..source_reference import SourceReference
from ..text import Text


@dataclass(frozen=True, slots=True, kw_only=True)
class Paragraph(SemanticRecord):
    """Retain ordered inline prose, mathematics, and citations.

    Attributes
    ----------
    type
        Stable ``paragraph`` wire discriminator.
    content
        Nonempty ordered tuple of text, inline mathematics, and citations.
    source_references
        Evidence spans supporting the paragraph as a whole.
    """

    JSON_TYPE: ClassVar[str] = "paragraph"

    type: Literal["paragraph"] = "paragraph"

    content: tuple[Text | InlineMath | Citation, ...] = field(
        metadata={"json_schema": {"minItems": 1, "maxItems": 16_384}}
    )
    source_references: tuple[SourceReference, ...] = field(
        default=(),
        metadata={"json_schema": {"maxItems": 256}},
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable paragraph discriminator.

        Returns
        -------
        str
            Exact ``paragraph`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate inline content and source-reference types.

        Raises
        ------
        TypeError
            If a content or source-reference member is unsupported.
        ValueError
            If content is empty or a tuple exceeds its cardinality bound.
        """

        super().__post_init__()
        self._validate_tuple(
            self.content,
            name="content",
            maximum=16_384,
            allow_empty=False,
        )
        if any(
            type(item) not in (Text, InlineMath, Citation)
            for item in self.content
        ):
            raise TypeError(
                "content must contain Text, InlineMath, or Citation values"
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
