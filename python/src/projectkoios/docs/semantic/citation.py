"""Semantic citation independent of rendered citation style."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from .citation_item import CitationItem
from .record import SemanticRecord
from .source_reference import SourceReference


@dataclass(frozen=True, slots=True, kw_only=True)
class Citation(SemanticRecord):
    """Group cited references at one semantic content location.

    Attributes
    ----------
    type
        Stable ``citation`` wire discriminator.
    items
        Nonempty ordered citation items with unique reference identities.
    source_references
        Evidence spans supporting the citation statement itself.
    """

    JSON_TYPE: ClassVar[str] = "citation"

    type: Literal["citation"] = "citation"

    items: tuple[CitationItem, ...] = field(
        metadata={"json_schema": {"minItems": 1, "maxItems": 128}}
    )
    source_references: tuple[SourceReference, ...] = field(
        default=(),
        metadata={"json_schema": {"maxItems": 256}},
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable citation discriminator.

        Returns
        -------
        str
            Exact ``citation`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate citation items, uniqueness, and source evidence.

        Raises
        ------
        TypeError
            If tuple members have unsupported concrete types.
        ValueError
            If ``items`` is empty, exceeds its bound, or repeats a reference
            identity.
        """

        super().__post_init__()
        self._validate_tuple(
            self.items,
            name="items",
            maximum=128,
            allow_empty=False,
        )
        if any(type(item) is not CitationItem for item in self.items):
            raise TypeError("items must contain CitationItem values")
        # One citation location cannot assign conflicting context to the same
        # bibliography identity through duplicate items.
        reference_ids: tuple[str, ...] = tuple(
            item.reference_id for item in self.items
        )
        if len(reference_ids) != len(set(reference_ids)):
            raise ValueError("citation reference identities must be unique")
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
