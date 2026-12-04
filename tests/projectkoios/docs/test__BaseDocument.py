"""Contracts for semantic document projections."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.docs.base.bibliography import BaseBibliography
from projectkoios.docs.base.document import BaseDocument
from projectkoios.docs.base.section import BaseSection


@dataclass(frozen=True, slots=True)
class _Document(BaseDocument):
    title: str
    document_id: str = "document-1"
    author: str = "Author"
    sections: tuple[BaseSection, ...] = ()
    bibliography: BaseBibliography | None = None

    def to_json(self) -> bytes:
        return f'{{"title":"{self.title}"}}\n'.encode()

    @classmethod
    def from_json(cls, wire: bytes) -> _Document:
        if wire != b'{"title":"Example"}\n':
            raise ValueError("unexpected wire value")
        return cls(title="Example")

    def to_md(self) -> str:
        return f"# {self.title}\n"

    def to_tex(self) -> str:
        return f"\\section{{{self.title}}}\n"


def test__BaseDocument__supports_complete_and_projected_formats() -> None:
    document = _Document(title="Example")

    assert _Document.from_json(document.to_json()) == document
    assert document.to_md() == "# Example\n"
    assert document.to_tex() == "\\section{Example}\n"
