"""Contracts for atomic semantic-document writes."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

import pytest
from projectkoios.docs.base.bibliography import BaseBibliography
from projectkoios.docs.base.document import BaseDocument
from projectkoios.docs.base.section import BaseSection
from projectkoios.docs.document_format import DocumentFormat
from projectkoios.docs.writing.document_write_request import (
    DocumentWriteRequest,
)
from projectkoios.docs.writing.document_writer import DocumentWriter


@dataclass(frozen=True, slots=True)
class _Document(BaseDocument):
    body: str
    document_id: str = "document-1"
    title: str = "example"
    author: str = "Author"
    sections: tuple[BaseSection, ...] = ()
    bibliography: BaseBibliography | None = None

    def to_json(self) -> bytes:
        return b'{"body":"example"}\n'

    @classmethod
    def from_json(cls, wire: bytes) -> _Document:
        if wire != b'{"body":"example"}\n':
            raise ValueError("unexpected wire value")
        return cls(body="example")

    def to_md(self) -> str:
        return f"# {self.body}\n"

    def to_tex(self) -> str:
        return f"\\section{{{self.body}}}\n"


def _request(*, digest: str | None) -> DocumentWriteRequest:
    return DocumentWriteRequest(
        document=_Document(body="example"),
        document_format=DocumentFormat.MARKDOWN,
        relative_path=PurePosixPath("docs/example.md"),
        expected_current_sha256=digest,
    )


def test__DocumentWriter__creates_and_replaces_with_reviewed_digest(
    tmp_path: Path,
) -> None:
    docs = tmp_path / "docs"
    docs.mkdir()
    writer = DocumentWriter(repository_root=tmp_path)

    created = writer.action(request=_request(digest=None))

    target = docs / "example.md"
    assert target.read_bytes() == b"# example\n"
    assert created.relative_path == PurePosixPath("docs/example.md")
    assert created.replaced_existing is False

    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    replaced = writer.action(request=_request(digest=digest))

    assert replaced.replaced_existing is True
    assert replaced.content_sha256 == digest


def test__DocumentWriter__rejects_unreviewed_existing_target(
    tmp_path: Path,
) -> None:
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "example.md").write_text("changed\n")

    writer = DocumentWriter(repository_root=tmp_path)

    with pytest.raises(FileExistsError):
        writer.action(request=_request(digest=None))


def test__DocumentWriteRequest__rejects_parent_traversal() -> None:
    with pytest.raises(ValueError, match="repository-relative"):
        DocumentWriteRequest(
            document=_Document(body="example"),
            document_format=DocumentFormat.MARKDOWN,
            relative_path=PurePosixPath("../example.md"),
            expected_current_sha256=None,
        )
