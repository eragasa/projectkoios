"""Contracts for generic semantic-document collections."""

from __future__ import annotations

from dataclasses import dataclass

import pytest
from projectkoios.docs.base.bibliography import BaseBibliography
from projectkoios.docs.base.document import BaseDocument
from projectkoios.docs.base.section import BaseSection
from projectkoios.docs.collections import DocumentCollection


@dataclass(frozen=True, slots=True)
class _Document(BaseDocument):
    document_id: str
    title: str = "Document"
    author: str = "Author"
    sections: tuple[BaseSection, ...] = ()
    bibliography: BaseBibliography | None = None

    def to_json(self) -> bytes:
        return b"{}\n"

    @classmethod
    def from_json(cls, wire: bytes) -> _Document:
        if wire != b"{}\n":
            raise ValueError("unexpected wire value")
        return cls(document_id="document-1")

    def to_md(self) -> str:
        return "# Document\n"

    def to_tex(self) -> str:
        return "\\section{Document}\n"


def test__DocumentCollection__preserves_order_and_identity_lookup() -> None:
    first = _Document(document_id="document-1")
    second = _Document(document_id="document-2")
    collection = DocumentCollection(documents=(first, second))

    assert tuple(collection) == (first, second)
    assert collection[0] is first
    assert collection.find(document_id="document-2") is second
    assert collection.require(document_id="document-1") is first


def test__DocumentCollection__rejects_duplicate_document_identity() -> None:
    with pytest.raises(ValueError, match="duplicate document_id"):
        DocumentCollection(
            documents=(
                _Document(document_id="document-1"),
                _Document(document_id="document-1"),
            )
        )
