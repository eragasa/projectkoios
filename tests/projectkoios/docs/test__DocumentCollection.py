"""Class-owned contracts for generic semantic-document collections.

These routine software-verification tests establish deterministic order and
identity lookup. They do not establish document-family schema conformance.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

import pytest
from projectkoios.docs.base.document import BaseDocument
from projectkoios.docs.bibliography import Bibliography
from projectkoios.docs.collections import DocumentCollection
from projectkoios.docs.section import DocumentSection
from projectkoios.serialization.typed_values import SerializableValue


@dataclass(frozen=True, slots=True)
class _Document(BaseDocument[DocumentSection]):
    """Supply one immutable document for collection testing."""

    document_id: str
    title: str = "Document"
    author: str | None = None
    sections: tuple[DocumentSection, ...] = ()
    bibliography: Bibliography | None = None

    def _mapping(self) -> Mapping[str, SerializableValue]:
        """Return the representative identity mapping."""

        return {"document_id": self.document_id}

    @classmethod
    def _from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> _Document:
        """Reconstruct one representative document from its mapping.

        Parameters
        ----------
        values
            Exact representative identity mapping.

        Returns
        -------
        _Document
            Reconstructed document with stable identity.
        """

        if set(values) != {"document_id"}:
            raise ValueError("unexpected document mapping")
        document_id: object = values["document_id"]
        if type(document_id) is not str:
            raise TypeError("document_id must be a string")
        return cls(document_id=document_id)

    def to_md(self) -> str:
        """Render the representative document as Markdown."""

        return "# Document\n"

    def to_tex(self) -> str:
        """Render the representative document as LaTeX."""

        return "\\section{Document}\n"


class TestDocumentCollection:
    """Own order, lookup, and identity uniqueness evidence."""

    def test__lookup__preserves_order_and_identity(self) -> None:
        """Return documents by position and exact semantic identity.

        Two distinct immutable documents provide the independent order and
        identity oracle. Passing does not establish filesystem discovery or
        cross-family compatibility.
        """

        first: _Document = _Document(document_id="document-1")
        second: _Document = _Document(document_id="document-2")
        collection: DocumentCollection[_Document] = DocumentCollection(
            documents=(first, second)
        )

        assert tuple(collection) == (first, second)
        assert collection[0] is first
        assert collection.find(document_id="document-2") is second
        assert collection.require(document_id="document-1") is first

    def test__construction__rejects_duplicate_document_identity(self) -> None:
        """Reject ambiguous lookup identities at construction.

        Two documents with the same explicit identity form the independent
        negative oracle. Passing does not establish identity quality beyond
        uniqueness within one collection.
        """

        with pytest.raises(ValueError, match="duplicate document_id"):
            DocumentCollection(
                documents=(
                    _Document(document_id="document-1"),
                    _Document(document_id="document-1"),
                )
            )
