"""Portable semantic bibliography-entry boundary."""

from __future__ import annotations

from abc import ABC, abstractmethod

from projectkoios.base import DataObjectModel


class BaseBibliographyEntry(DataObjectModel, ABC):
    """Define one exact citation-keyed bibliography entry."""

    __slots__ = ()

    citation_key: str

    @abstractmethod
    def to_bib(self) -> str:
        """Return one deterministic BibTeX entry."""
