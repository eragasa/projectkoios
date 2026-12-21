"""Bind authored book notes to source-numbered transcript evidence."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from hashlib import sha256

from projectkoios.base import (
    DataObjectActionizer,
    DataObjectActionRequest,
    DataObjectActionResult,
)
from projectkoios.docs.semantic.blocks.paragraph import Paragraph
from projectkoios.docs.semantic.blocks.sections.section import DocumentSection
from projectkoios.docs.semantic.document import SemanticDocument
from projectkoios.docs.semantic.source_reference import SourceReference
from projectkoios.docs.semantic.text import Text
from projectkoios.docs.semantic.transcript import SemanticTranscript

__all__ = ("ReadingNoteComposer", "ReadingNoteRequest", "ReadingNoteResult")

_SCOPE_SECTION_ID = "reading-note-scope"


@dataclass(frozen=True, slots=True, kw_only=True)
class ReadingNoteRequest(DataObjectActionRequest):
    """Identify one authored book note and its selected transcript evidence.

    Parameters
    ----------
    citekey
        Filename-safe edition key: ASCII letters, digits, hyphens and
        underscores, starting with a letter or digit.
    section_number
        One to three positive built-in integers in 1–99, in printed order:
        chapter, optional section, optional subsection. A missing level is
        omitted; zero is reserved for the book table of contents.
    draft
        An authored ``SemanticDocument``, not a ``SemanticTranscript``.
    transcript
        The exact diagnostic transcript cited by this note.
    transcript_span_ids
        An ordered selection of 1–256 span IDs from that transcript.
    reading_scope
        Author-supplied printed pages or sections actually read.
    transcript_coverage
        Author-supplied description of the portion covered by the selected
        transcript spans. It may be narrower than ``reading_scope``.
    """

    citekey: str
    section_number: tuple[int, ...]
    draft: SemanticDocument
    transcript: SemanticTranscript
    transcript_span_ids: tuple[str, ...]
    reading_scope: str
    transcript_coverage: str

    def __post_init__(self) -> None:
        """Reject invalid numbering, scope labels, and input record types."""
        if type(self.citekey) is not str or not re.fullmatch(
            r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", self.citekey
        ):
            raise ValueError("citekey must be a filename-safe edition key")
        if (
            type(self.section_number) is not tuple
            or not 1 <= len(self.section_number) <= 3
            or any(
                type(level) is not int or not 1 <= level <= 99
                for level in self.section_number
            )
        ):
            raise ValueError("section_number must have 1–3 integers in 1–99")
        if type(self.draft) is not SemanticDocument:
            raise TypeError("draft must be an authored SemanticDocument")
        if type(self.transcript) is not SemanticTranscript:
            raise TypeError("transcript must be a SemanticTranscript")
        if (
            type(self.transcript_span_ids) is not tuple
            or not 1 <= len(self.transcript_span_ids) <= 256
            or any(
                type(span_id) is not str or not span_id.strip()
                for span_id in self.transcript_span_ids
            )
            or len(set(self.transcript_span_ids))
            != len(self.transcript_span_ids)
        ):
            raise ValueError("transcript_span_ids must have 1–256 unique IDs")
        for scope in (self.reading_scope, self.transcript_coverage):
            if type(scope) is not str or not scope.strip():
                raise ValueError("both scope descriptions must be nonempty")
        if any(
            section.id == _SCOPE_SECTION_ID for section in self.draft.sections
        ):
            raise ValueError("draft uses the reserved reading scope section ID")

    @property
    def stem(self) -> str:
        """Return the source-numbered note name without an extension."""
        number: str = ".".join(f"{level:02d}" for level in self.section_number)
        return f"{self.citekey}_notes.{number}"

    @property
    def request_id(self) -> str:
        """Identify the exact input documents, evidence selection and scopes."""
        identity: bytes = json.dumps(
            {
                "contract": "projectkoios.docs.pdf.reading-note:v1",
                "stem": self.stem,
                "draft_sha256": sha256(self.draft.to_json()).hexdigest(),
                "transcript_sha256": sha256(
                    self.transcript.to_json()
                ).hexdigest(),
                "span_ids": self.transcript_span_ids,
                "reading_scope": self.reading_scope,
                "transcript_coverage": self.transcript_coverage,
            },
            sort_keys=True,
            ensure_ascii=True,
        ).encode("ascii")
        return f"reading-note-request:sha256:{sha256(identity).hexdigest()}"


@dataclass(frozen=True, slots=True, kw_only=True)
class ReadingNoteResult(DataObjectActionResult):
    """Return an unwritten reading note and the identity of its input.

    ``filename`` is a basename, not a path or a vault-write instruction.
    ``document`` is the composed semantic note. ``transcript_identity`` is
    retained for the caller's provenance rather than implying a new transcript.
    """

    request_id: str
    transcript_identity: str
    filename: str
    document: SemanticDocument


class ReadingNoteComposer(
    DataObjectActionizer[ReadingNoteRequest, ReadingNoteResult]
):
    """Bind an authored note to a source-ordered, explicit evidence selection.

    The composer checks membership and order in the supplied transcript. It
    does not read the PDF, corroborate author-supplied coverage, generate prose,
    format Markdown, write files, or mark the note independently reviewed.
    """

    __slots__ = ()

    def action(self, *, request: ReadingNoteRequest) -> ReadingNoteResult:
        """Return a semantic note without modifying either input document.

        Raises
        ------
        ValueError
            If an evidence ID is absent from the transcript or the supplied
            selection is not in transcript source order.
        """
        selected_ids: set[str] = set(request.transcript_span_ids)
        evidence: tuple[SourceReference, ...] = tuple(
            reference
            for reference in request.transcript.provenance
            if reference.span_id in selected_ids
        )
        if tuple(r.span_id for r in evidence) != request.transcript_span_ids:
            raise ValueError("select known spans in transcript source order")
        scope: DocumentSection = DocumentSection(
            id=_SCOPE_SECTION_ID,
            title="Reading scope",
            content=(
                Paragraph(
                    content=(
                        Text(value=f"Pages read: {request.reading_scope}"),
                    )
                ),
                Paragraph(
                    content=(
                        Text(
                            value="Transcript coverage: "
                            f"{request.transcript_coverage}"
                        ),
                    ),
                    source_references=evidence,
                ),
            ),
        )
        document: SemanticDocument = SemanticDocument(
            id=request.stem,
            title=request.draft.title,
            sections=(scope, *request.draft.sections),
        )
        return ReadingNoteResult(
            request_id=request.request_id,
            transcript_identity=request.transcript.transcript_identity,
            filename=f"{request.stem}.md",
            document=document,
        )
