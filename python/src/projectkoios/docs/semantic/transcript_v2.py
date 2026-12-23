"""Version-two owner-neutral semantic transcript specialization."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from .document_v2 import SemanticDocumentV2
from .source_reference import SourceReference

type _TranscriptV2Profile = Literal["projectkoios.docs.semantic-transcript:v2"]
type _TranscriptV2Type = Literal["semantic_transcript"]


@dataclass(frozen=True, slots=True, kw_only=True)
class SemanticTranscriptV2(SemanticDocumentV2):
    """Retain v1 transcript invariants over version-two semantic sections.

    Attributes
    ----------
    source_identity
        Identity of the one source represented by every provenance item.
    transcript_identity
        Distinct identity of the transcript artifact.
    provenance
        Nonempty ordered tuple of exact source references.
    source_span_ids
        Ordered span identities exactly matching ``provenance``.
    complete
        Whether represented transcript coverage is complete.
    limitations
        Nonempty diagnostic limitations when ``complete`` is false.

    Notes
    -----
    Document identity, title, v2 sections, profile, and discriminator are
    inherited from :class:`SemanticDocumentV2`.
    """

    SCHEMA_ID: ClassVar[str] = (
        "https://projectkoios.com/specs/json/docs/"
        "semantic-transcript/schema/v2/schema.json"
    )
    SCHEMA_VERSION: ClassVar[str] = "2.0.0"
    SCHEMA_TITLE: ClassVar[str] = (
        "Project Koios SemanticTranscript v2 DataObject"
    )
    SCHEMA_DESCRIPTION: ClassVar[str] = (
        "Closed generated contract for a version-two ordered semantic "
        "transcript with exact provenance, completeness, and limitations."
    )
    PROFILE_ID: ClassVar[str] = "projectkoios.docs.semantic-transcript:v2"
    JSON_TYPE: ClassVar[str] = "semantic_transcript"

    profile_id: _TranscriptV2Profile = (
        "projectkoios.docs.semantic-transcript:v2"  # type: ignore[assignment]
    )
    type: _TranscriptV2Type = "semantic_transcript"  # type: ignore[assignment]
    source_identity: str = field(
        metadata={
            "json_schema": {
                "minLength": 1,
                "maxLength": 512,
                "pattern": r"\S",
            }
        }
    )
    transcript_identity: str = field(
        metadata={
            "json_schema": {
                "minLength": 1,
                "maxLength": 512,
                "pattern": r"\S",
            }
        }
    )
    provenance: tuple[SourceReference, ...] = field(
        metadata={"json_schema": {"minItems": 1, "maxItems": 1_000_000}}
    )
    source_span_ids: tuple[str, ...] = field(
        metadata={
            "json_schema": {"minItems": 1, "maxItems": 1_000_000},
            "json_schema_items": {
                "minLength": 1,
                "maxLength": 512,
                "pattern": r"\S",
            },
        }
    )
    complete: bool
    limitations: tuple[str, ...] = field(
        default=(),
        metadata={
            "json_schema": {"maxItems": 4096},
            "json_schema_items": {
                "minLength": 1,
                "maxLength": 4096,
                "pattern": r"\S",
            },
        },
    )

    def __post_init__(self) -> None:
        """Validate exact v1 transcript invariants over the v2 document.

        Raises
        ------
        TypeError
            If provenance contains a non-:class:`SourceReference` value.
        ValueError
            If identities collide, provenance sources differ, span order or
            uniqueness fails, or an incomplete transcript omits limitations.
        """

        super().__post_init__()
        self._validate_text(
            self.source_identity,
            name="source_identity",
            maximum=512,
        )
        self._validate_text(
            self.transcript_identity,
            name="transcript_identity",
            maximum=512,
        )
        if self.source_identity == self.transcript_identity:
            raise ValueError(
                "source_identity and transcript_identity must differ"
            )
        self._validate_tuple(
            self.provenance,
            name="provenance",
            maximum=1_000_000,
            allow_empty=False,
        )
        if any(
            type(reference) is not SourceReference
            for reference in self.provenance
        ):
            raise TypeError("provenance must contain SourceReference values")
        if any(
            reference.source_identity != self.source_identity
            for reference in self.provenance
        ):
            raise ValueError(
                "provenance source identities must match source_identity"
            )
        self._validate_tuple(
            self.source_span_ids,
            name="source_span_ids",
            maximum=1_000_000,
            allow_empty=False,
        )
        for span_id in self.source_span_ids:
            self._validate_text(
                span_id,
                name="source_span_id",
                maximum=512,
            )
        expected_span_ids: tuple[str, ...] = tuple(
            reference.span_id for reference in self.provenance
        )
        if self.source_span_ids != expected_span_ids:
            raise ValueError(
                "source_span_ids must exactly match ordered provenance "
                "span_id values"
            )
        if len(set(self.source_span_ids)) != len(self.source_span_ids):
            raise ValueError("source_span_ids must be unique")
        self._validate_tuple(
            self.limitations,
            name="limitations",
            maximum=4096,
        )
        for limitation in self.limitations:
            self._validate_text(
                limitation,
                name="limitation",
                maximum=4096,
            )
        if not self.complete and not self.limitations:
            raise ValueError(
                "an incomplete semantic transcript must declare limitations"
            )
