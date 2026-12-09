"""Immutable citation-key-indexed semantic bibliography."""

from __future__ import annotations

from collections.abc import Iterator, Mapping
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import ClassVar, Literal, Self

from ..record import SemanticRecord
from .entry import BibliographyEntry


@dataclass(frozen=True, slots=True, kw_only=True)
class Bibliography(SemanticRecord, Mapping[str, BibliographyEntry]):
    """Own an ordered immutable collection of bibliography entries.

    Attributes
    ----------
    type
        Stable ``bibliography`` wire discriminator.
    entries
        Ordered entries with unique semantic identities and citation keys.

    Notes
    -----
    The mapping interface is keyed by ``citation_key``. Mutation-style
    operations return new bibliography values.
    """

    JSON_TYPE: ClassVar[str] = "bibliography"

    type: Literal["bibliography"] = "bibliography"

    entries: tuple[BibliographyEntry, ...] = field(
        default=(),
        metadata={"json_schema": {"maxItems": 100_000}},
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable bibliography discriminator.

        Returns
        -------
        str
            Exact ``bibliography`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate entry types and identity uniqueness.

        Raises
        ------
        TypeError
            If an entry is not an exact :class:`BibliographyEntry`.
        ValueError
            If entry identities or citation keys repeat, or cardinality
            exceeds 100,000 entries.
        """

        super().__post_init__()
        self._validate_tuple(
            value=self.entries,
            name="entries",
            maximum=100_000,
        )
        if any(type(entry) is not BibliographyEntry for entry in self.entries):
            raise TypeError("entries must contain BibliographyEntry values")
        ids: tuple[str, ...] = tuple(entry.id for entry in self.entries)
        citation_keys: tuple[str, ...] = tuple(
            entry.citation_key for entry in self.entries
        )
        if len(set(ids)) != len(ids):
            raise ValueError("bibliography entry ids must be unique")
        if len(set(citation_keys)) != len(citation_keys):
            raise ValueError("bibliography citation keys must be unique")

    def with_entry(self, *, entry: BibliographyEntry) -> Self:
        """Return a new bibliography containing one additional entry.

        Parameters
        ----------
        entry
            Validated entry to append in stable order.

        Returns
        -------
        Self
            New bibliography containing the existing entries and ``entry``.

        Raises
        ------
        TypeError
            If ``entry`` is not an exact :class:`BibliographyEntry`.
        ValueError
            If its identity or citation key is already present.
        """
        if type(entry) is not BibliographyEntry:
            raise TypeError("entry must be a BibliographyEntry")
        if entry.citation_key in self:
            raise ValueError("bibliography citation keys must be unique")
        if any(item.id == entry.id for item in self.entries):
            raise ValueError("bibliography entry ids must be unique")
        return type(self)(entries=(*self.entries, entry))

    def __getitem__(self, citation_key: str) -> BibliographyEntry:
        """Return the entry identified by a citation key.

        Parameters
        ----------
        citation_key
            Exact citation key to resolve.

        Returns
        -------
        BibliographyEntry
            Matching bibliography entry.

        Raises
        ------
        KeyError
            If no entry owns ``citation_key``.
        """

        for entry in self.entries:
            if entry.citation_key == citation_key:
                return entry
        raise KeyError(citation_key)

    def __iter__(self) -> Iterator[str]:
        """Yield citation keys in stable bibliography order.

        Yields
        ------
        str
            Citation key for each entry.
        """

        return (entry.citation_key for entry in self.entries)

    def __len__(self) -> int:
        """Return the number of bibliography entries.

        Returns
        -------
        int
            Entry count.
        """

        return len(self.entries)

    def entries_by_citation_key(
        self,
    ) -> Mapping[str, BibliographyEntry]:
        """Return an immutable lookup keyed by citation key.

        Returns
        -------
        Mapping[str, BibliographyEntry]
            Read-only citation-key lookup.
        """
        return MappingProxyType(
            {entry.citation_key: entry for entry in self.entries}
        )

    def entry_by_id(self, *, entry_id: str) -> BibliographyEntry:
        """Return one entry by stable semantic identity.

        Parameters
        ----------
        entry_id
            Exact semantic entry identity to resolve.

        Returns
        -------
        BibliographyEntry
            Matching bibliography entry.

        Raises
        ------
        KeyError
            If no entry owns ``entry_id``.
        """
        for entry in self.entries:
            if entry.id == entry_id:
                return entry
        raise KeyError(entry_id)
