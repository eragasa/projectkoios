"""Owner-neutral semantic transcript specialization."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from .document import SemanticDocument
from .source_reference import SourceReference

type _TranscriptProfile = Literal["projectkoios.docs.semantic-transcript:v1"]
type _TranscriptType = Literal["semantic_transcript"]


@dataclass(frozen=True, slots=True, kw_only=True)
class SemanticTranscript(SemanticDocument):
    """Retain ordered source provenance and transcript completeness.

    A transcript is diagnostic semantic evidence, not a final composed
    document. Owners derive a new ``SemanticDocument`` when composition and
    acceptance are complete; they do not mutate or demote this value.

    Attributes
    ----------
    source_identity
        Identity of the source artifact represented by every provenance item.
    transcript_identity
        Distinct identity of the transcript artifact.
    provenance
        Nonempty ordered source-span references.
    source_span_ids
        Ordered span identities exactly matching ``provenance``.
    complete
        Whether the transcript completely covers its declared source.
    limitations
        Declared limitations; required when ``complete`` is false.

    Notes
    -----
    Document identity, title, sections, profile, and discriminator are
    inherited from :class:`SemanticDocument`.
    """

    SCHEMA_ID: ClassVar[str] = (
        "https://projectkoios.com/specs/json/docs/"
        "semantic-transcript/schema/v1/schema.json"
    )
    SCHEMA_VERSION: ClassVar[str] = "1.0.0"
    SCHEMA_TITLE: ClassVar[str] = "Project Koios SemanticTranscript DataObject"
    SCHEMA_DESCRIPTION: ClassVar[str] = (
        "Closed generated contract for an ordered semantic transcript with "
        "exact provenance, completeness, and limitations."
    )
    PROFILE_ID: ClassVar[str] = "projectkoios.docs.semantic-transcript:v1"
    JSON_TYPE: ClassVar[str] = "semantic_transcript"

    # Frozen specializations intentionally narrow inherited wire literals;
    # MyPy does not model covariance for immutable dataclass fields.
    profile_id: _TranscriptProfile = "projectkoios.docs.semantic-transcript:v1"  # type: ignore[assignment]
    type: _TranscriptType = "semantic_transcript"  # type: ignore[assignment]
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
        """Validate transcript identity, order, and completeness contracts.

        Raises
        ------
        TypeError
            If provenance contains a non-:class:`SourceReference` value.
        ValueError
            If identities are invalid or equal, provenance belongs to another
            source, span order differs, span identities repeat, or an
            incomplete transcript omits limitations.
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
        # A transcript has one declared source identity; accepting provenance
        # from another source would make completeness claims ambiguous.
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
        # Redundant ordered span IDs make the source ordering contract explicit
        # and independently checkable in the wire representation.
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
        # Incompleteness without a limitation would lose the diagnostic reason
        # that distinguishes a transcript from an accepted final document.
        if not self.complete and not self.limitations:
            raise ValueError(
                "an incomplete semantic transcript must declare limitations"
            )
