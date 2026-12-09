"""Semantic non-ordinal paragraph list."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from ...record import SemanticRecord
from ..paragraph import Paragraph


@dataclass(frozen=True, slots=True, kw_only=True)
class BulletedList(SemanticRecord):
    """Group paragraphs without assigning ordinal meaning.

    Attributes
    ----------
    type
        Stable ``bulleted_list`` wire discriminator.
    items
        Nonempty ordered tuple of paragraph items.
    """

    JSON_TYPE: ClassVar[str] = "bulleted_list"

    type: Literal["bulleted_list"] = "bulleted_list"

    items: tuple[Paragraph, ...] = field(
        metadata={"json_schema": {"minItems": 1, "maxItems": 4096}}
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable bulleted-list discriminator.

        Returns
        -------
        str
            Exact ``bulleted_list`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate list cardinality and paragraph item types.

        Raises
        ------
        TypeError
            If an item is not an exact :class:`Paragraph`.
        ValueError
            If the list is empty or exceeds 4,096 items.
        """

        super().__post_init__()
        self._validate_tuple(
            self.items,
            name="items",
            maximum=4096,
            allow_empty=False,
        )
        if any(type(item) is not Paragraph for item in self.items):
            raise TypeError("items must contain Paragraph values")
