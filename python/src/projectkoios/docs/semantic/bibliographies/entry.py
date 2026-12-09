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

_CITATION_KEY_PATTERN: re.Pattern[str] = re.compile(r"^[^\s,{}()=]+$")


@dataclass(frozen=True, slots=True, kw_only=True)
class BibliographyEntry(SemanticRecord):
    """Retain one identified BibTeX- or BibLaTeX-compatible entry.

    Attributes
    ----------
    type
        Stable ``bibliography_entry`` wire discriminator.
    id
        Stable semantic identity referenced by citation items.
    citation_key
        Unique key used by citation-oriented presentation formats.
    entry_type
        Closed bibliography entry-type vocabulary.
    fields
        Nonempty ordered tuple of uniquely named entry fields.
    """

    JSON_TYPE: ClassVar[str] = "bibliography_entry"

    type: Literal["bibliography_entry"] = "bibliography_entry"

    id: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 512}}
    )
    citation_key: str = field(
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
        """Return the stable bibliography-entry discriminator.

        Returns
        -------
        str
            Exact ``bibliography_entry`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate entry identity, key, type, and unique field names.

        Raises
        ------
        TypeError
            If ``entry_type`` or a field has an unsupported concrete type.
        ValueError
            If identity or key text is invalid, fields are empty or out of
            bounds, or field names are duplicated.
        """

        super().__post_init__()
        self._validate_text(value=self.id, name="id", maximum=512)
        if (
            type(self.citation_key) is not str
            or _CITATION_KEY_PATTERN.fullmatch(self.citation_key) is None
        ):
            raise ValueError("citation_key is invalid")
        if len(self.citation_key) > 512:
            raise ValueError("citation_key exceeds 512 characters")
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
            raise TypeError("fields must contain BibliographyEntryField values")
        # A mapping-oriented bibliography cannot represent two source values
        # for the same normalized field name without ambiguity.
        names: tuple[str, ...] = tuple(item.name for item in self.fields)
        if len(set(names)) != len(names):
            raise ValueError("bibliography field names must be unique")

    def fields_by_name(self) -> Mapping[str, BibliographyEntryField]:
        """Return an immutable field lookup keyed by normalized name.

        Returns
        -------
        Mapping[str, BibliographyEntryField]
            Read-only lookup preserving the validated field values.
        """
        return MappingProxyType({item.name: item for item in self.fields})
