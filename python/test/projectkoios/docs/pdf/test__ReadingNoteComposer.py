"""Verify the pure book reading-note composition contract.

All inputs are synthetic. These tests assert software behavior, not the truth
of an authored note, adequacy of the coverage, or permission to publish it.
"""

from __future__ import annotations

from dataclasses import replace

import pytest
from projectkoios.docs.pdf.reading_note import (
    ReadingNoteComposer,
    ReadingNoteRequest,
    ReadingNoteResult,
)
from projectkoios.docs.semantic.blocks.paragraph import Paragraph
from projectkoios.docs.semantic.blocks.sections.section import DocumentSection
from projectkoios.docs.semantic.document import SemanticDocument
from projectkoios.docs.semantic.source_reference import SourceReference
from projectkoios.docs.semantic.text import Text
from projectkoios.docs.semantic.transcript import SemanticTranscript


class TestReadingNoteComposer:
    """Exercise composition, naming, and the boundary on evidence selection."""

    @staticmethod
    def _request() -> ReadingNoteRequest:
        """Create independent draft and transcript records for one excerpt.

        Returns
        -------
        ReadingNoteRequest
            Synthetic two-span source and a one-section authored draft.
        """
        refs: tuple[SourceReference, ...] = (
            SourceReference(source_identity="example-source", span_id="p6"),
            SourceReference(source_identity="example-source", span_id="p8"),
        )
        source_section: DocumentSection = DocumentSection(
            id="excerpt",
            title="Excerpt",
            content=(Paragraph(content=(Text(value="Source lettering."),)),),
            source_references=refs,
        )
        transcript: SemanticTranscript = SemanticTranscript(
            id="example-transcript",
            title="Transcript example",
            sections=(source_section,),
            source_identity="example-source",
            transcript_identity="example-excerpt",
            source_span_ids=("p6", "p8"),
            provenance=refs,
            complete=False,
            limitations=("Excerpt only.",),
        )
        draft: SemanticDocument = SemanticDocument(
            id="example-draft",
            title="Section notes",
            sections=(
                DocumentSection(
                    id="reader-inference",
                    title="Reader inference",
                    content=(
                        Paragraph(
                            content=(Text(value="Authored observation."),)
                        ),
                    ),
                ),
            ),
        )
        return ReadingNoteRequest(
            citekey="Example1966",
            section_number=(2, 2),
            draft=draft,
            transcript=transcript,
            transcript_span_ids=("p8",),
            reading_scope="printed pp. 6–9",
            transcript_coverage="printed p. 8",
        )

    def test__action__section_number__omits_absent_subsection(self) -> None:
        """A real two-level section gets two padded numbers in its basename."""
        result: ReadingNoteResult = ReadingNoteComposer().action(
            request=self._request()
        )
        assert result.filename == "Example1966_notes.02.02.md"
        assert result.document.id == "Example1966_notes.02.02"

    def test__action__section_number__preserves_subsection(self) -> None:
        """A three-level source locator keeps its third padded number."""
        request: ReadingNoteRequest = replace(
            self._request(), section_number=(2, 4, 3)
        )
        result: ReadingNoteResult = ReadingNoteComposer().action(
            request=request
        )
        assert result.filename == "Example1966_notes.02.04.03.md"

    def test__action__coverage__binds_only_selected_span(self) -> None:
        """The read-page label is separate from selected transcript evidence."""
        request: ReadingNoteRequest = self._request()
        result: ReadingNoteResult = ReadingNoteComposer().action(
            request=request
        )
        read, covered = result.document.sections[0].content
        assert read == Paragraph(
            content=(Text(value="Pages read: printed pp. 6–9"),)
        )
        assert covered == Paragraph(
            content=(Text(value="Transcript coverage: printed p. 8"),),
            source_references=(
                SourceReference(source_identity="example-source", span_id="p8"),
            ),
        )
        assert result.transcript_identity == "example-excerpt"

    def test__action__body__uses_authored_sections_only(self) -> None:
        """Composing the scope does not copy or rewrite the transcript body."""
        request: ReadingNoteRequest = self._request()
        result: ReadingNoteResult = ReadingNoteComposer().action(
            request=request
        )
        assert result.document.sections[1:] == request.draft.sections
        assert b"Source lettering." not in result.document.to_json()

    @pytest.mark.parametrize(
        "span_ids",
        (
            pytest.param(("p9",), id="outside-transcript"),
            pytest.param(("p8", "p6"), id="reversed-source-order"),
        ),
    )
    def test__action__evidence__rejects_invalid_selection(
        self, *, span_ids: tuple[str, ...]
    ) -> None:
        """No scope section is returned for absent or reordered evidence.

        Parameters
        ----------
        span_ids
            Either an uncaptured span or the captured spans reversed.
        """
        request: ReadingNoteRequest = replace(
            self._request(), transcript_span_ids=span_ids
        )
        with pytest.raises(
            ValueError, match="known spans in transcript source order"
        ):
            ReadingNoteComposer().action(request=request)

    def test__request_id__reading_scope__distinguishes_authored_scope(
        self,
    ) -> None:
        """The same title and evidence do not erase a changed reading claim."""
        original: ReadingNoteRequest = self._request()
        changed: ReadingNoteRequest = replace(
            original, reading_scope="printed pp. 6–8"
        )
        assert original.request_id != changed.request_id
        assert original.request_id == self._request().request_id

    def test__request__section_number__reserves_zero_for_toc(self) -> None:
        """A note cannot take chapter zero, reserved for the book index."""
        with pytest.raises(ValueError, match="section_number"):
            replace(self._request(), section_number=(0,))
