"""Class-owned contracts for the generic ``BaseDocument`` boundary.

These routine software-verification tests establish generic section
specialization and optional document components. They do not establish any
configured document-family schema or publication authority.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from projectkoios.docs.base.document import BaseDocument
from projectkoios.docs.bibliography import Bibliography
from projectkoios.docs.section import DocumentSection
from projectkoios.serialization.typed_values import SerializableValue


@dataclass(frozen=True, slots=True)
class _Document(BaseDocument[DocumentSection]):
    """Supply one complete generic document for boundary testing."""

    title: str
    document_id: str = "document-1"
    author: str | None = None
    sections: tuple[DocumentSection, ...] = ()
    bibliography: Bibliography | None = None

    def _mapping(self) -> Mapping[str, SerializableValue]:
        """Return the representative document mapping."""

        return {"title": self.title}

    @classmethod
    def _from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> _Document:
        """Reconstruct the representative document from its mapping.

        Parameters
        ----------
        values
            Exact representative document mapping.

        Returns
        -------
        _Document
            Reconstructed representative document.
        """

        if set(values) != {"title"} or type(values.get("title")) is not str:
            raise ValueError("unexpected document mapping")
        title: object = values["title"]
        assert isinstance(title, str)
        return cls(title=title)

    def to_md(self) -> str:
        """Render the representative document as Markdown."""

        return f"# {self.title}\n"

    def to_tex(self) -> str:
        """Render the representative document as LaTeX."""

        return f"\\section{{{self.title}}}\n"


class TestBaseDocument:
    """Own evidence for generic sections and optional document components."""

    def test__specialization__supports_optional_components_and_outputs(
        self,
    ) -> None:
        """Retain empty sections and absent author and bibliography directly.

        Exact JSON reconstruction and rendered strings are independent oracles
        for the representative implementation. Explicit ``None`` and empty
        tuples prove that universal components require no placeholder values.
        Passing does not establish a concrete family schema.
        """

        document: _Document = _Document(title="Example")

        assert _Document.from_json(document.to_json()) == document
        assert document.author is None
        assert document.sections == ()
        assert document.bibliography is None
        assert document.to_md() == "# Example\n"
        assert document.to_tex() == "\\section{Example}\n"
