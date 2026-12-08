"""Semantic Architecture documents built from universal document components."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Self

from projectkoios.docs.base.document import BaseDocument
from projectkoios.docs.bibliography import Bibliography
from projectkoios.docs.latex.text import text_with_inline_equations_to_tex
from projectkoios.docs.section import DocumentSection
from projectkoios.docs.structured_section import (
    StructuredDocumentMappingReader,
    StructuredDocumentSectionCodec,
)
from projectkoios.serialization.typed_values import SerializableValue

_ARCHITECTURE_SCHEMA_ID = (
    "https://projectkoios.com/specs/json/architecture/schema/v0/schema.json"
)


@dataclass(frozen=True, slots=True)
class ArchitectureDocumentSection(DocumentSection):
    """Specialize universal sections for Architecture document blocks.

    Parameters
    ----------
    title
        Nonempty Architecture section title.
    content
        Ordered wire-compatible universal components and nested Architecture
        sections.
    """

    def __post_init__(self) -> None:
        """Validate universal and Architecture wire-shape invariants.

        Raises
        ------
        TypeError
            A component cannot be represented by the Architecture wire shape.
        ValueError
            The title, content, or code-block language is invalid.
        """

        DocumentSection.__post_init__(self)
        _ARCHITECTURE_SECTION_CODEC.validate_section(section=self)

    @classmethod
    def from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> ArchitectureDocumentSection:
        """Reconstruct one recursive section from its exact wire mapping.

        Parameters
        ----------
        values
            Exact section mapping after strict schema validation.

        Returns
        -------
        ArchitectureDocumentSection
            Validated Architecture section specialization.
        """

        section: ArchitectureDocumentSection = (
            _ARCHITECTURE_SECTION_CODEC.from_mapping(values=values)
        )
        return section

    def to_mapping(self) -> Mapping[str, SerializableValue]:
        """Return this section's exact blocks/children wire mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Exact Architecture section fields.
        """

        return _ARCHITECTURE_SECTION_CODEC.to_mapping(section=self)


_ARCHITECTURE_SECTION_CODEC = StructuredDocumentSectionCodec(
    family_name="architecture",
    section_type=ArchitectureDocumentSection,
)


@dataclass(frozen=True, slots=True)
class ArchitectureDocumentIndex(
    BaseDocument[ArchitectureDocumentSection]
):
    """Represent one complete authoritative Architecture document.

    Parameters
    ----------
    schema_id
        Exact supported Architecture schema identity.
    schema_version
        Supported Architecture schema version, currently one.
    architecture_id
        Stable semantic Architecture identity.
    architecture_version
        Human-authored Architecture version.
    status
        Closed Architecture lifecycle status.
    title
        Human-readable document title.
    sections
        Nonempty ordered Architecture section inventory.
    """

    schema_id: str
    schema_version: int
    architecture_id: str
    architecture_version: str
    status: str
    title: str
    sections: tuple[ArchitectureDocumentSection, ...]
    document_id: str = field(init=False)
    author: str | None = field(default=None, init=False)
    bibliography: Bibliography | None = field(default=None, init=False)

    def __post_init__(self) -> None:
        """Validate Architecture identity, status, and section invariants.

        Raises
        ------
        TypeError
            An identity value or section inventory has the wrong type.
        ValueError
            Schema identity, version, status, or section presence is invalid.
        """

        object.__setattr__(self, "document_id", self.architecture_id)
        if self.schema_id != _ARCHITECTURE_SCHEMA_ID:
            raise ValueError("architecture schema identity is unsupported")
        if type(self.schema_version) is not int or self.schema_version != 1:
            raise ValueError("architecture schema_version must be 1")
        values: tuple[str, ...] = (
            self.architecture_id,
            self.architecture_version,
            self.status,
            self.title,
        )
        if any(type(value) is not str or not value for value in values):
            raise ValueError("architecture identity fields must be nonempty")
        if self.status not in {"Draft", "Proposed", "Accepted", "Superseded"}:
            raise ValueError("architecture status is unsupported")
        if type(self.sections) is not tuple or not self.sections:
            raise ValueError("architecture sections must be a nonempty tuple")
        if not all(
            isinstance(section, ArchitectureDocumentSection)
            for section in self.sections
        ):
            raise TypeError(
                "architecture sections must contain "
                "ArchitectureDocumentSection values"
            )

    def _mapping(self) -> Mapping[str, SerializableValue]:
        """Return the exact authoritative Architecture field mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Exact schema-shaped Architecture mapping.
        """

        return {
            "$schema": self.schema_id,
            "schema_version": self.schema_version,
            "architecture_id": self.architecture_id,
            "architecture_version": self.architecture_version,
            "status": self.status,
            "title": self.title,
            "sections": [section.to_mapping() for section in self.sections],
        }

    @classmethod
    def _from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Reconstruct one complete document from its exact mapping.

        Parameters
        ----------
        values
            Exact Architecture mapping after typed JSON decoding.

        Returns
        -------
        Self
            Validated immutable Architecture document.
        """

        reader = StructuredDocumentMappingReader(
            values=values,
            family_name="architecture",
        )
        reader.require_keys(
            expected={
                "$schema",
                "schema_version",
                "architecture_id",
                "architecture_version",
                "status",
                "title",
                "sections",
            },
            label="architecture document",
        )
        sections: list[ArchitectureDocumentSection] = []
        for value in reader.values_list(
            name="sections",
            label="architecture sections",
        ):
            if not isinstance(value, Mapping):
                raise TypeError("architecture section must be a mapping")
            sections.append(ArchitectureDocumentSection.from_mapping(value))
        return cls(
            schema_id=reader.string(name="$schema", label="schema identity"),
            schema_version=reader.integer(
                name="schema_version",
                label="schema_version",
            ),
            architecture_id=reader.string(
                name="architecture_id",
                label="architecture_id",
            ),
            architecture_version=reader.string(
                name="architecture_version",
                label="architecture_version",
            ),
            status=reader.string(name="status", label="status"),
            title=reader.string(name="title", label="title"),
            sections=tuple(sections),
        )

    def to_md(self) -> str:
        """Render the complete semantic Architecture document as Markdown.

        Returns
        -------
        str
            Deterministic Markdown ending in exactly one newline.
        """

        blocks: list[str] = [f"# {self.title}"]
        blocks.extend(
            section.to_md(heading_level=2).render().rstrip()
            for section in self.sections
        )
        return "\n\n".join(blocks) + "\n"

    def to_tex(self) -> str:
        """Render the complete semantic Architecture document as LaTeX.

        Returns
        -------
        str
            Deterministic LaTeX ending in exactly one newline.
        """

        blocks: list[str] = [
            f"\\section*{{{text_with_inline_equations_to_tex(self.title)}}}"
        ]
        blocks.extend(
            section.to_tex(section_level=0).render().rstrip()
            for section in self.sections
        )
        return "\n\n".join(blocks) + "\n"
