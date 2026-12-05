"""Shared semantic state for nonempty document lists."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.base import DataObjectModel
from projectkoios.docs.paragraph import Paragraph
from projectkoios.serialization.lists import DataList


@dataclass(frozen=True, slots=True)
class DocumentList(DataObjectModel):
    """Represent shared immutable paragraph items for a document list.

    Parameters
    ----------
    items
        Nonempty ordered semantic paragraph inventory.

    Notes
    -----
    Source order is retained by every specialization. A concrete specialization
    determines whether positions assert ordinal sequence or only stable
    presentation order.
    """

    items: DataList[Paragraph]

    def __post_init__(self) -> None:
        """Validate the exact immutable paragraph inventory.

        Raises
        ------
        TypeError
            ``items`` is not a ``DataList`` or contains another value type.
        ValueError
            ``items`` is empty.
        """

        if not isinstance(self.items, DataList):
            raise TypeError("document list items must be DataList")
        if not self.items:
            raise ValueError("document list must not be empty")
        if not all(isinstance(item, Paragraph) for item in self.items):
            raise TypeError("document list must contain only Paragraph values")
