"""Semantic Policy documents built from universal document components."""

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

_POLICY_SCHEMA_ID = (
    "https://projectkoios.com/specs/json/policy/schema/v0/schema.json"
)


@dataclass(frozen=True, slots=True)
class PolicyDocumentSection(DocumentSection):
    """Specialize universal sections for Policy document blocks.

    Parameters
    ----------
    title
        Nonempty Policy section title.
    content
        Ordered wire-compatible universal components and nested Policy
        sections.
    """

    def __post_init__(self) -> None:
        """Validate universal and Policy wire-shape invariants.

        Raises
        ------
        TypeError
            A component cannot be represented by the Policy wire shape.
        ValueError
            The title, content, or code-block language is invalid.
        """

        DocumentSection.__post_init__(self)
        _POLICY_SECTION_CODEC.validate_section(section=self)

    @classmethod
    def from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> PolicyDocumentSection:
        """Reconstruct one recursive section from its exact wire mapping.

        Parameters
        ----------
        values
            Exact section mapping after strict schema validation.

        Returns
        -------
        PolicyDocumentSection
            Validated Policy section specialization.
        """

        section: PolicyDocumentSection = _POLICY_SECTION_CODEC.from_mapping(
            values=values
        )
        return section

    def to_mapping(self) -> Mapping[str, SerializableValue]:
        """Return this section's exact blocks/children wire mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Exact Policy section fields.
        """

        return _POLICY_SECTION_CODEC.to_mapping(section=self)


_POLICY_SECTION_CODEC = StructuredDocumentSectionCodec(
    family_name="policy",
    section_type=PolicyDocumentSection,
)


@dataclass(frozen=True, slots=True)
class PolicyDocumentIndex(BaseDocument[PolicyDocumentSection]):
    """Represent one complete authoritative Policy leaf document.

    Parameters
    ----------
    schema_id
        Exact supported Policy schema identity.
    schema_version
        Supported Policy schema version, currently one.
    policy_id
        Stable semantic Policy identity.
    policy_version
        Human-authored Policy version.
    status
        Closed Policy lifecycle status.
    title
        Human-readable document title.
    sections
        Nonempty ordered Policy section inventory.
    """

    schema_id: str
    schema_version: int
    policy_id: str
    policy_version: str
    status: str
    title: str
    sections: tuple[PolicyDocumentSection, ...]
    document_id: str = field(init=False)
    author: str | None = field(default=None, init=False)
    bibliography: Bibliography | None = field(default=None, init=False)

    def __post_init__(self) -> None:
        """Validate Policy identity, status, and section invariants.

        Raises
        ------
        TypeError
            An identity value or section inventory has the wrong type.
        ValueError
            Schema identity, version, status, or section presence is invalid.
        """

        object.__setattr__(self, "document_id", self.policy_id)
        if self.schema_id != _POLICY_SCHEMA_ID:
            raise ValueError("policy schema identity is unsupported")
        if type(self.schema_version) is not int or self.schema_version != 1:
            raise ValueError("policy schema_version must be 1")
        values: tuple[str, ...] = (
            self.policy_id,
            self.policy_version,
            self.status,
            self.title,
        )
        if any(type(value) is not str or not value for value in values):
            raise ValueError("policy identity fields must be nonempty")
        if self.status not in {"Draft", "Proposed", "Accepted", "Superseded"}:
            raise ValueError("policy status is unsupported")
        if type(self.sections) is not tuple or not self.sections:
            raise ValueError("policy sections must be a nonempty tuple")
        if not all(
            isinstance(section, PolicyDocumentSection)
            for section in self.sections
        ):
            raise TypeError(
                "policy sections must contain PolicyDocumentSection values"
            )

    def _mapping(self) -> Mapping[str, SerializableValue]:
        """Return the exact authoritative Policy leaf field mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Exact schema-shaped Policy leaf mapping.
        """

        return {
            "$schema": self.schema_id,
            "schema_version": self.schema_version,
            "policy_id": self.policy_id,
            "policy_version": self.policy_version,
            "status": self.status,
            "title": self.title,
            "sections": [section.to_mapping() for section in self.sections],
        }

    @classmethod
    def _from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Reconstruct one complete Policy leaf from its exact mapping.

        Parameters
        ----------
        values
            Exact Policy mapping after typed JSON decoding.

        Returns
        -------
        Self
            Validated immutable Policy leaf document.
        """

        reader = StructuredDocumentMappingReader(
            values=values,
            family_name="policy",
        )
        reader.require_keys(
            expected={
                "$schema",
                "schema_version",
                "policy_id",
                "policy_version",
                "status",
                "title",
                "sections",
            },
            label="policy document",
        )
        sections: list[PolicyDocumentSection] = []
        for value in reader.values_list(
            name="sections",
            label="policy sections",
        ):
            if not isinstance(value, Mapping):
                raise TypeError("policy section must be a mapping")
            sections.append(PolicyDocumentSection.from_mapping(value))
        return cls(
            schema_id=reader.string(name="$schema", label="schema identity"),
            schema_version=reader.integer(
                name="schema_version",
                label="schema_version",
            ),
            policy_id=reader.string(name="policy_id", label="policy_id"),
            policy_version=reader.string(
                name="policy_version",
                label="policy_version",
            ),
            status=reader.string(name="status", label="status"),
            title=reader.string(name="title", label="title"),
            sections=tuple(sections),
        )

    def to_md(self) -> str:
        """Render the complete semantic Policy leaf as Markdown.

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
        """Render the complete semantic Policy leaf as LaTeX.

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
