"""Semantic mathematical proof content."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from ..record import SemanticRecord
from ..source_reference import SourceReference
from .display_math import DisplayMath
from .paragraph import Paragraph


@dataclass(frozen=True, slots=True, kw_only=True)
class Proof(SemanticRecord):
    """Represent one identified proof without presentation markup.

    Attributes
    ----------
    type
        Stable ``proof`` wire discriminator.
    id
        Stable proof identity within its owning document context.
    title
        Optional semantic proof title.
    content
        Nonempty ordered tuple of paragraphs and display mathematics.
    source_references
        Evidence spans supporting the proof.
    """

    JSON_TYPE: ClassVar[str] = "proof"

    type: Literal["proof"] = "proof"

    id: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 512}}
    )
    title: str | None = field(
        default=None,
        metadata={"json_schema": {"minLength": 1, "maxLength": 4096}},
    )
    content: tuple[Paragraph | DisplayMath, ...] = field(
        metadata={"json_schema": {"minItems": 1, "maxItems": 16_384}}
    )
    source_references: tuple[SourceReference, ...] = field(
        default=(),
        metadata={"json_schema": {"maxItems": 256}},
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable proof discriminator.

        Returns
        -------
        str
            Exact ``proof`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate proof identity, content, and source evidence.

        Raises
        ------
        TypeError
            If a content or source-reference member is unsupported.
        ValueError
            If required text is empty or a tuple exceeds its bound.
        """

        super().__post_init__()
        self._validate_text(value=self.id, name="id", maximum=512)
        self._validate_optional_text(
            value=self.title,
            name="title",
            maximum=4096,
        )
        self._validate_tuple(
            self.content,
            name="content",
            maximum=16_384,
            allow_empty=False,
        )
        if any(
            type(item) not in (Paragraph, DisplayMath) for item in self.content
        ):
            raise TypeError(
                "proof content must contain Paragraph or DisplayMath"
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
