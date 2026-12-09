"""Complete semantic bibliography entry."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import ClassVar, Literal

from ..record import SemanticRecord
from .entry_field import BibliographyEntryField
from .type import BibliographyEntryType

_CITEKEY_PATTERN = re.compile(r"^[^\s,{}()=]+$")


@dataclass(frozen=True, slots=True, kw_only=True)
class BibliographyEntry(SemanticRecord):
    """Retain one identified BibTeX or BibLaTeX entry."""

    JSON_TYPE: ClassVar[str] = "bibliography_entry"

    type: Literal["bibliography_entry"] = "bibliography_entry"

    id: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 512}}
    )
    citekey: str = field(
        metadata={
            "json_schema": {
                "pattern": "^[^\\s,{}()=]+$",
                "maxLength": 512,
            }
        }
    )
    entry_type: BibliographyEntryType
    fields: tuple[BibliographyEntryField, ...] = field(
        metadata={"json_schema": {"minItems": 1, "maxItems": 4096}}
    )

    @classmethod
    def record_type(cls) -> str:
        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        super().__post_init__()
        self._validate_text(self.id, name="id", maximum=512)
        if (
            type(self.citekey) is not str
            or _CITEKEY_PATTERN.fullmatch(self.citekey) is None
        ):
            raise ValueError("citekey is invalid")
        if len(self.citekey) > 512:
            raise ValueError("citekey exceeds 512 characters")
        if type(self.entry_type) is not BibliographyEntryType:
            raise TypeError("entry_type must be a BibliographyEntryType")
        self._validate_tuple(
            self.fields,
            name="fields",
            maximum=4096,
            allow_empty=False,
        )
        if any(
            type(item) is not BibliographyEntryField for item in self.fields
        ):
            raise TypeError(
                "fields must contain BibliographyEntryField values"
            )
        names = tuple(item.name for item in self.fields)
        if len(set(names)) != len(names):
            raise ValueError("bibliography field names must be unique")

    def fields_by_name(self) -> Mapping[str, BibliographyEntryField]:
        """Return an immutable field lookup keyed by normalized name."""
        return MappingProxyType({item.name: item for item in self.fields})
