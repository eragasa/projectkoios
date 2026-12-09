"""One reference item within a semantic citation."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from .citation_locator import CitationLocator
from .record import SemanticRecord


@dataclass(frozen=True, slots=True, kw_only=True)
class CitationItem(SemanticRecord):
    """Cite one stable bibliography identity with optional context.

    Attributes
    ----------
    type
        Stable ``citation_item`` wire discriminator.
    reference_id
        Stable identity of the referenced bibliography entry.
    locator
        Optional source subdivision associated with the citation.
    prefix
        Optional semantic text placed before the rendered citation.
    suffix
        Optional semantic text placed after the rendered citation.
    """

    JSON_TYPE: ClassVar[str] = "citation_item"

    type: Literal["citation_item"] = "citation_item"

    reference_id: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 512}}
    )
    locator: CitationLocator | None = None
    prefix: str | None = field(
        default=None,
        metadata={"json_schema": {"minLength": 1, "maxLength": 1024}},
    )
    suffix: str | None = field(
        default=None,
        metadata={"json_schema": {"minLength": 1, "maxLength": 1024}},
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable citation-item discriminator.

        Returns
        -------
        str
            Exact ``citation_item`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate reference identity, locator type, and optional affixes.

        Raises
        ------
        TypeError
            If ``locator`` is not a :class:`CitationLocator` or ``None``.
        ValueError
            If a text field is empty or exceeds its character bound.
        """

        super().__post_init__()
        self._validate_text(
            self.reference_id,
            name="reference_id",
            maximum=512,
        )
        if (
            self.locator is not None
            and type(self.locator) is not CitationLocator
        ):
            raise TypeError("locator must be CitationLocator or None")
        self._validate_optional_text(
            self.prefix,
            name="prefix",
            maximum=1024,
        )
        self._validate_optional_text(
            self.suffix,
            name="suffix",
            maximum=1024,
        )
