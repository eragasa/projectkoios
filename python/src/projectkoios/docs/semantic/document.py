"""Concrete presentation-neutral semantic document."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import ClassVar, Literal

from projectkoios.docs.base.semantic_document import BaseSemanticDocument
from projectkoios.json_schema import (
    DataObjectSchemaGenerationRequest,
    DataObjectSchemaGenerationResult,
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

    Attributes
    ----------
    profile_id
        Stable semantic-document wire-profile identity.
    type
        Stable ``semantic_document`` wire discriminator.
    id
        Stable document identity.
    title
        Nonempty human-readable document title.
    sections
        Nonempty ordered tuple of top-level document sections.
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
        """Return the stable semantic-document discriminator.

        Returns
        -------
        str
            Exact ``semantic_document`` wire value.
        """

        return cls.JSON_TYPE

    @classmethod
    def document_profile_id(cls) -> str:
        """Return the exact semantic-document profile identity.

        Returns
        -------
        str
            Stable profile identity associated with the v1 wire contract.
        """

        return cls.PROFILE_ID

    def __post_init__(self) -> None:
        """Validate structural and correlated semantic-document state.

        Raises
        ------
        TypeError
            If a section is not an exact :class:`DocumentSection`.
        ValueError
            If identity or title text is invalid, or sections are empty or
            exceed 4,096 items.
        """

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
        """Return the model-first Draft 2020-12 schema for this document.

        Returns
        -------
        dict[str, object]
            Generated JSON Schema object with string keys.

        Raises
        ------
        TypeError
            If the shared generator does not return a JSON object.
        """

        result: DataObjectSchemaGenerationResult = (
            DataObjectSchemaGenerator().action(
                request=DataObjectSchemaGenerationRequest(
                    model_type=cls,
                    schema_id=cls.SCHEMA_ID,
                    schema_version=cls.SCHEMA_VERSION,
                    title=cls.SCHEMA_TITLE,
                    description=cls.SCHEMA_DESCRIPTION,
                )
            )
        )
        # Decode the generator bytes independently so callers receive an
        # ordinary JSON object rather than generator-owned result state.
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
