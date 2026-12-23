"""Version-two semantic mathematical proof content."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from ..record import SemanticRecord
from ..source_reference import SourceReference
from .paragraph import Paragraph
from .tagged_display_math import TaggedDisplayMath


@dataclass(frozen=True, slots=True, kw_only=True)
class ProofV2(SemanticRecord):
    """Represent one proof whose display mathematics uses the v2 contract."""

    JSON_TYPE: ClassVar[str] = "proof"

    type: Literal["proof"] = "proof"
    id: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 512}}
    )
    title: str | None = field(
        default=None,
        metadata={"json_schema": {"minLength": 1, "maxLength": 4096}},
    )
    content: tuple[Paragraph | TaggedDisplayMath, ...] = field(
        metadata={"json_schema": {"minItems": 1, "maxItems": 16_384}}
    )
    source_references: tuple[SourceReference, ...] = field(
        default=(),
        metadata={"json_schema": {"maxItems": 256}},
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable proof discriminator."""

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate proof identity, v2 content, and source evidence."""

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
            type(item) not in (Paragraph, TaggedDisplayMath)
            for item in self.content
        ):
            raise TypeError(
                "proof v2 content must contain Paragraph or TaggedDisplayMath"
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
