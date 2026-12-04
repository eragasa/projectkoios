"""Portable semantic document boundary for Project Koios."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Self

from projectkoios.base import DataObjectModel
from projectkoios.docs.base.bibliography import BaseBibliography
from projectkoios.docs.base.section import BaseSection


class BaseDocument(DataObjectModel, ABC):
    """Define complete semantic state and deterministic document projections.

    Attributes
    ----------
    document_id
        Stable semantic document identity.
    title
        Human-readable document title.
    author
        Human-readable document author.
    sections
        Ordered top-level semantic sections.
    bibliography
        Optional semantic bibliography used to resolve inline citations and
        produce bibliography projections.

    Notes
    -----
    Implementations own semantic projections but do not own filesystem access.
    Encoding and atomic persistence remain writer responsibilities.
    """

    __slots__ = ()

    document_id: str
    title: str
    author: str
    sections: tuple[BaseSection, ...]
    bibliography: BaseBibliography | None

    @abstractmethod
    def to_json(self) -> bytes:
        """Serialize the complete semantic document to canonical JSON.

        Returns
        -------
        bytes
            UTF-8 canonical JSON ending in exactly one newline.
        """

    @classmethod
    @abstractmethod
    def from_json(cls, wire: bytes) -> Self:
        """Reconstruct a complete semantic document from canonical JSON.

        Parameters
        ----------
        wire
            Canonical JSON bytes produced by :meth:`to_json`.

        Returns
        -------
        BaseDocument
            Validated concrete document instance.

        Raises
        ------
        TypeError
            The root value or one of its represented fields has an invalid
            runtime type.
        ValueError
            JSON syntax, schema identity, field identity, or a semantic
            document invariant is invalid.
        """

    @abstractmethod
    def to_md(self) -> str:
        """Render the complete document as Markdown text.

        Returns
        -------
        str
            Deterministic Markdown ending in exactly one newline.
        """

    @abstractmethod
    def to_tex(self) -> str:
        """Render the complete document as LaTeX text.

        Returns
        -------
        str
            Deterministic LaTeX ending in exactly one newline.
        """
