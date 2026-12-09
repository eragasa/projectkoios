"""Reference from semantic content to exact owner evidence."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from .record import SemanticRecord


@dataclass(frozen=True, slots=True, kw_only=True)
class SourceReference(SemanticRecord):
    """Refer to one exact span of owner-controlled source evidence.

    Attributes
    ----------
    type
        Stable ``source_reference`` wire discriminator.
    source_identity
        Identity of the source artifact that owns the referenced span.
    span_id
        Source-owner-defined identity of the exact referenced span.

    Notes
    -----
    The record retains identities only. It does not embed, retrieve, or
    validate the source representation itself.
    """

    JSON_TYPE: ClassVar[str] = "source_reference"

    type: Literal["source_reference"] = "source_reference"

    source_identity: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 512}}
    )
    span_id: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 512}}
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable source-reference discriminator.

        Returns
        -------
        str
            Exact ``source_reference`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate bounded source and span identities.

        Raises
        ------
        ValueError
            If either identity is empty or exceeds 512 characters.
        """

        super().__post_init__()
        self._validate_text(
            self.source_identity,
            name="source_identity",
            maximum=512,
        )
        self._validate_text(
            value=self.span_id,
            name="span_id",
            maximum=512,
        )
