"""One exact field retained from a bibliography entry."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import ClassVar, Literal

from ..record import SemanticRecord

_FIELD_NAME_PATTERN: re.Pattern[str] = re.compile(r"^[a-z][a-z0-9_-]*$")


@dataclass(frozen=True, slots=True, kw_only=True)
class BibliographyEntryField(SemanticRecord):
    """Retain one normalized bibliography-entry field and source value.

    Attributes
    ----------
    type
        Stable ``bibliography_field`` wire discriminator.
    name
        Normalized lowercase field name accepted by the closed pattern.
    value
        Exact nonempty source value without presentation conversion.
    """

    JSON_TYPE: ClassVar[str] = "bibliography_field"

    type: Literal["bibliography_field"] = "bibliography_field"

    name: str = field(
        metadata={
            "json_schema": {
                "pattern": "^[a-z][a-z0-9_-]*$",
                "maxLength": 128,
            }
        }
    )
    value: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 1_000_000}}
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable bibliography-field discriminator.

        Returns
        -------
        str
            Exact ``bibliography_field`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate the normalized field name and bounded value.

        Raises
        ------
        ValueError
            If ``name`` violates the field-name pattern or ``value`` is empty
            or exceeds 1,000,000 characters.
        """

        super().__post_init__()
        if (
            type(self.name) is not str
            or _FIELD_NAME_PATTERN.fullmatch(self.name) is None
        ):
            raise ValueError("bibliography field name is invalid")
        self._validate_text(
            value=self.value,
            name="value",
            maximum=1_000_000,
        )
