"""Concrete presentation-neutral semantic document."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import ClassVar, Literal

from projectkoios.docs.base.semantic_document import BaseSemanticDocument
from projectkoios.json_schema import (
    DataObjectSchemaGenerationRequest,
    DataObjectSchemaGenerator,
)

from .blocks.sections.section import DocumentSection
from .record import SemanticRecord


@dataclass(frozen=True, slots=True, kw_only=True)
class SemanticDocument(BaseSemanticDocument, SemanticRecord):
    """Represent one closed semantic document independent of rendering.

    Upstream transcript, layout, note, and direct-authoring owners construct
    this presentation-neutral result. Renderer owners consume it without
    acquiring extraction, workflow, acceptance, or publication authority.
    """

    SCHEMA_ID: ClassVar[str] = (
        "https://projectkoios.com/specs/json/docs/"
        "semantic-document/schema/v1/schema.json"
    )
    SCHEMA_VERSION: ClassVar[str] = "1.0.0"
    SCHEMA_TITLE: ClassVar[str] = "Project Koios SemanticDocument DataObject"
    SCHEMA_DESCRIPTION: ClassVar[str] = (
        "Closed generated contract for the presentation-neutral semantic "
        "document algebra."
    )
    PROFILE_ID: ClassVar[str] = "projectkoios.docs.semantic-document:v1"
    JSON_TYPE: ClassVar[str] = "semantic_document"

    profile_id: Literal["projectkoios.docs.semantic-document:v1"] = (
        "projectkoios.docs.semantic-document:v1"
    )
    type: Literal["semantic_document"] = "semantic_document"
    id: str = field(
        metadata={
            "json_schema": {
                "minLength": 1,
                "maxLength": 512,
                "pattern": r"\S",
            }
        }
    )
    title: str = field(
        metadata={
            "json_schema": {
                "minLength": 1,
                "maxLength": 4096,
                "pattern": r"\S",
            }
        }
    )
    sections: tuple[DocumentSection, ...] = field(
        metadata={"json_schema": {"minItems": 1, "maxItems": 4096}}
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable semantic-document discriminator."""

        return cls.JSON_TYPE

    @classmethod
    def document_profile(cls) -> str:
        """Return the exact semantic-document profile identity."""

        return cls.PROFILE_ID

    def __post_init__(self) -> None:
        """Validate structural and correlated semantic-document state."""

        super().__post_init__()
        self._validate_text(value=self.id, name="id", maximum=512)
        self._validate_text(value=self.title, name="title", maximum=4096)
        self._validate_tuple(
            value=self.sections,
            name="sections",
            maximum=4096,
            allow_empty=False,
        )
        if any(
            type(section) is not DocumentSection for section in self.sections
        ):
            raise TypeError("sections must contain DocumentSection values")

    @classmethod
    def json_schema(cls) -> dict[str, object]:
        """Return the model-first Draft 2020-12 schema for this document."""

        result = DataObjectSchemaGenerator().action(
            request=DataObjectSchemaGenerationRequest(
                model_type=cls,
                schema_id=cls.SCHEMA_ID,
                schema_version=cls.SCHEMA_VERSION,
                title=cls.SCHEMA_TITLE,
                description=cls.SCHEMA_DESCRIPTION,
            )
        )
        decoded: object = json.loads(result.schema_bytes)
        if not isinstance(decoded, dict) or not all(
            type(key) is str for key in decoded
        ):
            raise TypeError(
                "generated semantic-document schema must be an object"
            )
        return {
            key: value for key, value in decoded.items() if type(key) is str
        }
