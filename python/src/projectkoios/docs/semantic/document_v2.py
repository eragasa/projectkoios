"""Version-two presentation-neutral semantic document."""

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

from .blocks.sections.section_v2 import DocumentSectionV2
from .record import SemanticRecord


@dataclass(frozen=True, slots=True, kw_only=True)
class SemanticDocumentV2(BaseSemanticDocument, SemanticRecord):
    """Represent one document whose displays use the v2 semantic contract.

    Attributes
    ----------
    profile_id
        Stable ``projectkoios.docs.semantic-document:v2`` profile identity.
    type
        Stable ``semantic_document`` wire discriminator.
    id
        Stable document identity.
    title
        Nonempty human-readable document title.
    sections
        Nonempty ordered tuple of exact :class:`DocumentSectionV2` values.
    """

    SCHEMA_ID: ClassVar[str] = (
        "https://projectkoios.com/specs/json/docs/"
        "semantic-document/schema/v2/schema.json"
    )
    SCHEMA_VERSION: ClassVar[str] = "2.0.0"
    SCHEMA_TITLE: ClassVar[str] = "Project Koios SemanticDocument v2 DataObject"
    SCHEMA_DESCRIPTION: ClassVar[str] = (
        "Closed generated contract for the version-two presentation-neutral "
        "semantic document algebra."
    )
    PROFILE_ID: ClassVar[str] = "projectkoios.docs.semantic-document:v2"
    JSON_TYPE: ClassVar[str] = "semantic_document"

    profile_id: Literal["projectkoios.docs.semantic-document:v2"] = (
        "projectkoios.docs.semantic-document:v2"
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
    sections: tuple[DocumentSectionV2, ...] = field(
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
        """Return the exact v2 semantic-document profile identity.

        Returns
        -------
        str
            Stable ``projectkoios.docs.semantic-document:v2`` identity.
        """

        return cls.PROFILE_ID

    def __post_init__(self) -> None:
        """Validate document identity, title, and version-matched sections.

        Raises
        ------
        TypeError
            If a section is not an exact :class:`DocumentSectionV2` value.
        ValueError
            If document text or section cardinality bounds fail.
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
            type(section) is not DocumentSectionV2 for section in self.sections
        ):
            raise TypeError("sections must contain DocumentSectionV2 values")

    @classmethod
    def json_schema(cls) -> dict[str, object]:
        """Return the model-first Draft 2020-12 schema for this document.

        Returns
        -------
        dict[str, object]
            Generated JSON Schema object with built-in string keys.

        Raises
        ------
        TypeError
            If the shared generator does not return a JSON object.

        Notes
        -----
        Correlated row invariants remain runtime-owner validation where the
        generated schema model cannot express them without a second authority.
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
        decoded: object = json.loads(result.schema_bytes)
        if not isinstance(decoded, dict) or not all(
            type(key) is str for key in decoded
        ):
            raise TypeError(
                "generated semantic-document v2 schema must be an object"
            )
        return {
            key: value for key, value in decoded.items() if type(key) is str
        }
