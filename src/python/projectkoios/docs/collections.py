"""Immutable generic collections of semantic documents."""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from typing import overload

from projectkoios.docs.base.document import BaseDocument
from projectkoios.docs.section import DocumentSection


@dataclass(frozen=True, slots=True)
class DocumentCollection[
    DocumentT: BaseDocument[DocumentSection]
](Sequence[DocumentT]):
    """Provide ordered, identity-unique access to semantic documents."""

    documents: tuple[DocumentT, ...]

    def __post_init__(self) -> None:
        if type(self.documents) is not tuple:
            raise TypeError("documents must be a built-in tuple")
        observed: set[str] = set()
        for document in self.documents:
            if not isinstance(document, BaseDocument):
                raise TypeError("every item must be a BaseDocument")
            document_id = document.document_id
            if type(document_id) is not str or not document_id:
                raise ValueError("every document_id must be a nonempty string")
            if document_id in observed:
                raise ValueError(f"duplicate document_id: {document_id!r}")
            observed.add(document_id)

    def __len__(self) -> int:
        return len(self.documents)

    def __iter__(self) -> Iterator[DocumentT]:
        return iter(self.documents)

    @overload
    def __getitem__(self, index: int) -> DocumentT: ...

    @overload
    def __getitem__(self, index: slice) -> tuple[DocumentT, ...]: ...

    def __getitem__(
        self,
        index: int | slice,
    ) -> DocumentT | tuple[DocumentT, ...]:
        return self.documents[index]

    def find(self, *, document_id: str) -> DocumentT | None:
        """Return a document by exact identity, or None when absent."""
        for document in self.documents:
            if document.document_id == document_id:
                return document
        return None

    def require(self, *, document_id: str) -> DocumentT:
        """Return a document by exact identity or raise KeyError."""
        document = self.find(document_id=document_id)
        if document is None:
            raise KeyError(document_id)
        return document
