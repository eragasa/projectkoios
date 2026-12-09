"""Semantic plain text."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from .record import SemanticRecord


@dataclass(frozen=True, slots=True, kw_only=True)
class Text(SemanticRecord):
    """Retain plain Unicode text without presentation escaping.

    Attributes
    ----------
    type
        Stable ``text`` wire discriminator.
    value
        Nonempty Unicode text in its semantic, unescaped form.
    """

    JSON_TYPE: ClassVar[str] = "text"

    type: Literal["text"] = "text"

    value: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 1_000_000}}
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable text discriminator.

        Returns
        -------
        str
            Exact ``text`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate the bounded nonempty text value.

        Raises
        ------
        ValueError
            If ``value`` is empty or exceeds 1,000,000 characters.
        """

        super().__post_init__()
        self._validate_text(
            value=self.value,
            name="value",
            maximum=1_000_000,
        )
