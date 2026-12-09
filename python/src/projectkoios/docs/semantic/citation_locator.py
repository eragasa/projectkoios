"""Structured locator for one cited source location."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from .record import SemanticRecord


@dataclass(frozen=True, slots=True, kw_only=True)
class CitationLocator(SemanticRecord):
    """Identify one subdivision within a cited source.

    Attributes
    ----------
    type
        Stable ``citation_locator`` wire discriminator.
    kind
        Locator category, such as ``page``, ``section``, or ``equation``.
    value
        Source-local locator value interpreted by the source owner.
    """

    JSON_TYPE: ClassVar[str] = "citation_locator"

    type: Literal["citation_locator"] = "citation_locator"

    kind: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 64}}
    )
    value: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 512}}
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable citation-locator discriminator.

        Returns
        -------
        str
            Exact ``citation_locator`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate the bounded locator kind and value.

        Raises
        ------
        ValueError
            If either field is empty or exceeds its character bound.
        """

        super().__post_init__()
        self._validate_text(value=self.kind, name="kind", maximum=64)
        self._validate_text(value=self.value, name="value", maximum=512)
