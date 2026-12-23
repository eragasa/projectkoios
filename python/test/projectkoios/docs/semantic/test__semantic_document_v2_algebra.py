"""Independent software evidence for the semantic-document v2 algebra.

The artifact owner is the closed v2 semantic family, including explicit row
numbering, version-matched composition, canonical reconstruction, generated
schemas, and the single-value v1 migration boundary. Synthetic values prove
software behavior only; they do not establish source truth or rendering.
"""

from __future__ import annotations

import json

import jsonschema
import pytest
from projectkoios.docs.semantic.blocks.display_math import DisplayMath
from projectkoios.docs.semantic.blocks.sections.section import DocumentSection
from projectkoios.docs.semantic.blocks.sections.section_v2 import (
    DocumentSectionV2,
)
from projectkoios.docs.semantic.blocks.tagged_display_math import (
    DisplayMathEnvironment,
    DisplayMathRowNumbering,
    TaggedDisplayMath,
    TaggedDisplayMathRow,
)
from projectkoios.docs.semantic.display_math_migration import (
    migrate_display_math_v1_to_v2,
)
from projectkoios.docs.semantic.document import SemanticDocument
from projectkoios.docs.semantic.document_v2 import SemanticDocumentV2
from projectkoios.docs.semantic.math_notation import MathNotation
from projectkoios.docs.semantic.source_reference import SourceReference
from projectkoios.docs.semantic.transcript_v2 import SemanticTranscriptV2

_SOURCE_ID: str = "source-document:sha256:" + "2" * 64
_SPAN_ID: str = "source-span:sha256:" + "3" * 64


class TestSemanticDocumentV2Algebra:
    """Own bounded evidence for the public v2 records and migration."""

    def test__tagged_display_math__round_trips_exact_rows(self) -> None:
        """Verify canonical reconstruction preserves explicit row state."""

        source: SourceReference = SourceReference(
            source_identity=_SOURCE_ID,
            span_id=_SPAN_ID,
        )
        value: TaggedDisplayMath = TaggedDisplayMath(
            environment=DisplayMathEnvironment.ALIGN,
            rows=(
                TaggedDisplayMathRow(
                    expression=r"a&=b",
                    numbering=DisplayMathRowNumbering.TAGGED,
                    visible_tag="A.1",
                    label="eq:A.1",
                ),
                TaggedDisplayMathRow(
                    expression=r"c&=d",
                    numbering=DisplayMathRowNumbering.SUPPRESSED,
                ),
            ),
            notation=MathNotation.LATEX,
            math_profile_id="projectkoios-math-latex-v1",
            source_references=(source,),
        )

        assert TaggedDisplayMath.from_json(value.to_json()) == value
        assert json.loads(value.to_json())["rows"][1] == {
            "expression": r"c&=d",
            "label": None,
            "numbering": "suppressed",
            "type": "tagged_display_math_row",
            "visible_tag": None,
        }

    def test__tagged_display_math__rejects_unrepresented_numbering(
        self,
    ) -> None:
        """Verify correlated row and equation cardinality failures close."""

        with pytest.raises(ValueError, match="must declare visible_tag"):
            TaggedDisplayMathRow(
                expression="a=b",
                numbering=DisplayMathRowNumbering.TAGGED,
            )
        with pytest.raises(ValueError, match="must not declare"):
            TaggedDisplayMathRow(
                expression="a=b",
                numbering=DisplayMathRowNumbering.SUPPRESSED,
                visible_tag="1",
            )
        with pytest.raises(ValueError, match="exactly one row"):
            TaggedDisplayMath(
                environment=DisplayMathEnvironment.EQUATION,
                rows=(
                    TaggedDisplayMathRow(
                        expression="a=b",
                        numbering=DisplayMathRowNumbering.SUPPRESSED,
                    ),
                    TaggedDisplayMathRow(
                        expression="c=d",
                        numbering=DisplayMathRowNumbering.SUPPRESSED,
                    ),
                ),
                notation=MathNotation.LATEX,
                math_profile_id="projectkoios-math-latex-v1",
            )

    def test__semantic_document_v2__rejects_v1_sections_and_schema_mix(
        self,
    ) -> None:
        """Verify runtime and generated schema reject v1-mixed documents."""

        row: TaggedDisplayMathRow = TaggedDisplayMathRow(
            expression="a=b",
            numbering=DisplayMathRowNumbering.TAGGED,
            visible_tag="1",
        )
        display: TaggedDisplayMath = TaggedDisplayMath(
            environment=DisplayMathEnvironment.EQUATION,
            rows=(row,),
            notation=MathNotation.LATEX,
            math_profile_id="projectkoios-math-latex-v1",
        )
        value: SemanticDocumentV2 = SemanticDocumentV2(
            id="document-v2",
            title="Document v2",
            sections=(
                DocumentSectionV2(
                    id="section-v2",
                    title="Section v2",
                    content=(display,),
                ),
            ),
        )

        assert SemanticDocumentV2.from_json(value.to_json()) == value
        jsonschema.Draft202012Validator(
            SemanticDocumentV2.json_schema()
        ).validate(json.loads(value.to_json()))
        with pytest.raises(TypeError, match="DocumentSectionV2"):
            SemanticDocumentV2(
                id="mixed",
                title="Mixed",
                sections=(  # type: ignore[arg-type]
                    DocumentSection(id="v1", title="V1"),
                ),
            )
        mixed: dict[str, object] = dict(json.loads(value.to_json()))
        mixed["profile_id"] = SemanticDocument.PROFILE_ID
        with pytest.raises(jsonschema.ValidationError):
            jsonschema.Draft202012Validator(
                SemanticDocumentV2.json_schema()
            ).validate(mixed)

    def test__semantic_transcript_v2__retains_provenance_invariants(
        self,
    ) -> None:
        """Verify ordered source and completeness rules remain exact."""

        source: SourceReference = SourceReference(
            source_identity=_SOURCE_ID,
            span_id=_SPAN_ID,
        )
        section: DocumentSectionV2 = DocumentSectionV2(
            id="section-v2",
            title="Section v2",
        )
        transcript: SemanticTranscriptV2 = SemanticTranscriptV2(
            id="transcript-v2",
            title="Transcript v2",
            sections=(section,),
            source_identity=_SOURCE_ID,
            transcript_identity="transcript:sha256:" + "4" * 64,
            provenance=(source,),
            source_span_ids=(_SPAN_ID,),
            complete=True,
        )

        assert (
            SemanticTranscriptV2.from_json(transcript.to_json()) == transcript
        )
        with pytest.raises(ValueError, match="must declare limitations"):
            SemanticTranscriptV2(
                id="incomplete",
                title="Incomplete",
                sections=(section,),
                source_identity=_SOURCE_ID,
                transcript_identity="transcript:sha256:" + "5" * 64,
                provenance=(source,),
                source_span_ids=(_SPAN_ID,),
                complete=False,
            )

    def test__migration__preserves_v1_state_and_rejects_inference(self) -> None:
        """Verify only explicit single-row equation migration is admitted."""

        source: SourceReference = SourceReference(
            source_identity=_SOURCE_ID,
            span_id=_SPAN_ID,
        )
        value: DisplayMath = DisplayMath(
            expression=r"E=mc^2",
            notation=MathNotation.LATEX,
            math_profile_id="projectkoios-math-latex-v1",
            label="eq:energy",
            source_references=(source,),
        )
        migrated: TaggedDisplayMath = migrate_display_math_v1_to_v2(
            value=value,
            environment=DisplayMathEnvironment.EQUATION,
            visible_tag="1.2",
        )

        assert migrated.rows == (
            TaggedDisplayMathRow(
                expression=value.expression,
                numbering=DisplayMathRowNumbering.TAGGED,
                visible_tag="1.2",
                label=value.label,
            ),
        )
        assert migrated.notation is value.notation
        assert migrated.math_profile_id == value.math_profile_id
        assert migrated.source_references == value.source_references
        with pytest.raises(ValueError, match="only the equation"):
            migrate_display_math_v1_to_v2(
                value=value,
                environment=DisplayMathEnvironment.ALIGN,
                visible_tag="1.2",
            )
        with pytest.raises(ValueError, match="safe display identifier"):
            migrate_display_math_v1_to_v2(
                value=DisplayMath(
                    expression=value.expression,
                    notation=value.notation,
                    math_profile_id=value.math_profile_id,
                    label="unsafe label",
                ),
                environment=DisplayMathEnvironment.EQUATION,
                visible_tag="1.2",
            )
