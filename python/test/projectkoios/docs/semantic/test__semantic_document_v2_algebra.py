"""Independent software evidence for the semantic-document v2 algebra.

The artifact owner is the closed v2 semantic family: explicit display rows,
version-matched composition, typed reconstruction, generated schemas,
transcript invariants, and the single-value v1 migration boundary. The tests
use immutable synthetic values and exact contract-derived expectations.
Passing establishes only routine software verification; it does not establish
source truth, mathematical correctness, renderer behavior, publication
readiness, or human acceptance.
"""

from __future__ import annotations

import hashlib
import json
from typing import cast

import jsonschema
import pytest
from projectkoios.docs.semantic.blocks.display_math import DisplayMath
from projectkoios.docs.semantic.blocks.proof_v2 import ProofV2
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
from projectkoios.docs.semantic.transcript import SemanticTranscript
from projectkoios.docs.semantic.transcript_v2 import SemanticTranscriptV2
from projectkoios.serialization.typed_values import SerializableValue

_SOURCE_ID: str = "source-document:sha256:" + "2" * 64
_SPAN_ID: str = "source-span:sha256:" + "3" * 64
_TRANSCRIPT_ID: str = "transcript:sha256:" + "4" * 64
_V1_DOCUMENT_BYTE_COUNT: int = 867
_V1_DOCUMENT_SHA256: str = (
    "0a742cb00bbf4c138fa084f53add76066dc82a37976bbb7191af747b30e13eef"
)
_V1_TRANSCRIPT_BYTE_COUNT: int = 1164
_V1_TRANSCRIPT_SHA256: str = (
    "bfca2fac7de0b55bcab34a8f226dfc5b5bf306049ee5223da02f045779035efb"
)


class TestSemanticDocumentV2Algebra:
    """Own routine evidence for the public v2 records and migration.

    Each test exercises a public construction, mapping, schema, or migration
    boundary against an independently stated exact expectation. Helpers only
    construct shared immutable synthetic values and carry no evidence claim.
    """

    def _source_reference(
        self,
        *,
        source_identity: str = _SOURCE_ID,
        span_id: str = _SPAN_ID,
    ) -> SourceReference:
        """Return one synthetic source reference for the owning tests.

        Parameters
        ----------
        source_identity
            Explicit synthetic source identity.
        span_id
            Explicit synthetic span identity.

        Returns
        -------
        SourceReference
            Immutable reference with exactly the supplied identities.

        Notes
        -----
        The value proves representation and correlation only; it does not
        claim that an external source artifact exists.
        """

        return SourceReference(
            source_identity=source_identity,
            span_id=span_id,
        )

    def _tagged_row(
        self,
        *,
        expression: str = r"a&=b",
        visible_tag: str = "A.1",
        label: str | None = "eq:A.1",
    ) -> TaggedDisplayMathRow:
        """Return one explicitly tagged synthetic display row.

        Parameters
        ----------
        expression
            Opaque row expression retained without parsing.
        visible_tag
            Explicit safe visible tag.
        label
            Optional independent safe cross-reference label.

        Returns
        -------
        TaggedDisplayMathRow
            Validated tagged row with the supplied represented state.
        """

        return TaggedDisplayMathRow(
            expression=expression,
            numbering=DisplayMathRowNumbering.TAGGED,
            visible_tag=visible_tag,
            label=label,
        )

    def _section(
        self,
        *,
        content: tuple[TaggedDisplayMath, ...] = (),
    ) -> DocumentSectionV2:
        """Return one version-matched section for document tests.

        Parameters
        ----------
        content
            Ordered tagged displays placed directly in the section.

        Returns
        -------
        DocumentSectionV2
            Immutable v2 section containing exactly ``content``.
        """

        return DocumentSectionV2(
            id="section-v2",
            title="Section v2",
            content=content,
        )

    def test__v1_regression__retains_exact_document_and_transcript_bytes(
        self,
    ) -> None:
        """Verify the accepted v1 document and transcript bytes remain exact.

        Notes
        -----
        Byte counts and SHA-256 values were recorded independently from
        ``main@79eef9368d2fe18b542b9c952daf1c53f6c60b27`` before this v2
        implementation. They establish compatibility for this fixed fixture,
        not every possible v1 value or renderer output.
        """

        source: SourceReference = SourceReference(
            source_identity="source:v1",
            span_id="span:v1",
        )
        display: DisplayMath = DisplayMath(
            expression="a=b",
            notation=MathNotation.LATEX,
            math_profile_id="latex-v1",
            label="eq:1",
            source_references=(source,),
        )
        document: SemanticDocument = SemanticDocument(
            id="document:v1",
            title="Document v1",
            sections=(
                DocumentSection(
                    id="section:v1",
                    title="Section v1",
                    content=(display,),
                    source_references=(source,),
                ),
            ),
        )
        transcript: SemanticTranscript = SemanticTranscript(
            id=document.id,
            title=document.title,
            sections=document.sections,
            source_identity="source:v1",
            transcript_identity="transcript:v1",
            provenance=(source,),
            source_span_ids=("span:v1",),
            complete=True,
        )
        document_wire: bytes = document.to_json()
        transcript_wire: bytes = transcript.to_json()

        assert len(document_wire) == _V1_DOCUMENT_BYTE_COUNT
        assert hashlib.sha256(document_wire).hexdigest() == _V1_DOCUMENT_SHA256
        assert len(transcript_wire) == _V1_TRANSCRIPT_BYTE_COUNT
        assert (
            hashlib.sha256(transcript_wire).hexdigest() == _V1_TRANSCRIPT_SHA256
        )

    @pytest.mark.parametrize(
        ("environment", "rows", "expected_numbering"),
        (
            pytest.param(
                DisplayMathEnvironment.EQUATION,
                (
                    TaggedDisplayMathRow(
                        expression="a=b",
                        numbering=DisplayMathRowNumbering.TAGGED,
                        visible_tag="1",
                    ),
                ),
                ("tagged",),
                id="single-row-equation",
            ),
            pytest.param(
                DisplayMathEnvironment.ALIGN,
                (
                    TaggedDisplayMathRow(
                        expression=r"a&=b",
                        numbering=DisplayMathRowNumbering.TAGGED,
                        visible_tag="A.1",
                    ),
                ),
                ("tagged",),
                id="single-row-align",
            ),
            pytest.param(
                DisplayMathEnvironment.ALIGN,
                (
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
                ("tagged", "suppressed"),
                id="multi-row-align",
            ),
            pytest.param(
                DisplayMathEnvironment.GATHER,
                (
                    TaggedDisplayMathRow(
                        expression="a=b",
                        numbering=DisplayMathRowNumbering.TAGGED,
                        visible_tag="G.1",
                    ),
                ),
                ("tagged",),
                id="single-row-gather",
            ),
            pytest.param(
                DisplayMathEnvironment.GATHER,
                (
                    TaggedDisplayMathRow(
                        expression="a=b",
                        numbering=DisplayMathRowNumbering.SUPPRESSED,
                    ),
                    TaggedDisplayMathRow(
                        expression="c=d",
                        numbering=DisplayMathRowNumbering.TAGGED,
                        visible_tag="G.2",
                    ),
                ),
                ("suppressed", "tagged"),
                id="multi-row-gather",
            ),
        ),
    )
    def test__tagged_display_math__round_trips_supported_environments(
        self,
        environment: DisplayMathEnvironment,
        rows: tuple[TaggedDisplayMathRow, ...],
        expected_numbering: tuple[str, ...],
    ) -> None:
        """Verify exact reconstruction for every reviewed environment.

        Parameters
        ----------
        environment
            Explicit equation, align, or gather partition.
        rows
            Independently constructed tagged and suppressed row state.
        expected_numbering
            Exact wire numbering values expected in row order.

        Notes
        -----
        Equality proves represented-state preservation only; rendering remains
        outside this slice.
        """

        source: SourceReference = self._source_reference()
        value: TaggedDisplayMath = TaggedDisplayMath(
            environment=environment,
            rows=rows,
            notation=MathNotation.LATEX,
            math_profile_id="projectkoios-math-latex-v1",
            source_references=(source,),
        )
        wire: bytes = value.to_json()
        represented: dict[str, object] = cast(
            dict[str, object],
            json.loads(wire),
        )
        represented_rows: list[dict[str, object]] = cast(
            list[dict[str, object]],
            represented["rows"],
        )

        assert TaggedDisplayMath.from_json(wire=wire) == value
        assert represented["environment"] == environment.to_wire()
        assert tuple(row["numbering"] for row in represented_rows) == (
            expected_numbering
        )
        assert represented["source_references"] == [
            {
                "source_identity": _SOURCE_ID,
                "span_id": _SPAN_ID,
                "type": "source_reference",
            }
        ]

    def test__tagged_display_math_row__requires_tag_for_tagged_state(
        self,
    ) -> None:
        """Verify a tagged row cannot omit represented visible numbering.

        Notes
        -----
        The exact failure establishes the row correlation only; it does not
        validate LaTeX tag syntax beyond the reviewed safe-token contract.
        """

        with pytest.raises(ValueError, match="must declare visible_tag"):
            TaggedDisplayMathRow(
                expression="a=b",
                numbering=DisplayMathRowNumbering.TAGGED,
            )

    def test__tagged_display_math_row__rejects_state_on_suppressed_row(
        self,
    ) -> None:
        """Verify suppressed rows carry neither visible tags nor labels.

        Notes
        -----
        Suppression is explicit represented state and cannot retain hidden
        numbering or cross-reference state.
        """

        with pytest.raises(ValueError, match="must not declare"):
            TaggedDisplayMathRow(
                expression="a=b",
                numbering=DisplayMathRowNumbering.SUPPRESSED,
                visible_tag="1",
            )

    @pytest.mark.parametrize(
        ("visible_tag", "label"),
        (
            pytest.param("unsafe tag", None, id="space-in-visible-tag"),
            pytest.param("1", "unsafe/label", id="slash-in-label"),
            pytest.param("x" * 513, None, id="oversized-visible-tag"),
        ),
    )
    def test__tagged_display_math_row__rejects_unsafe_identifiers(
        self,
        visible_tag: str,
        label: str | None,
    ) -> None:
        """Verify visible tags and labels satisfy the closed ASCII grammar.

        Parameters
        ----------
        visible_tag
            Invalid candidate visible tag for the partition.
        label
            Optional invalid candidate label for the partition.

        Notes
        -----
        Each partition violates the reviewed ASCII grammar or exact length
        bound while retaining otherwise valid tagged-row state.
        """

        with pytest.raises(ValueError, match="safe display identifier"):
            TaggedDisplayMathRow(
                expression="a=b",
                numbering=DisplayMathRowNumbering.TAGGED,
                visible_tag=visible_tag,
                label=label,
            )

    @pytest.mark.parametrize(
        "expression",
        (
            pytest.param("", id="empty-expression"),
            pytest.param("x" * 262_145, id="oversized-expression"),
        ),
    )
    def test__tagged_display_math_row__rejects_invalid_expression_bounds(
        self,
        expression: str,
    ) -> None:
        """Verify opaque expressions remain nonempty and bounded.

        Parameters
        ----------
        expression
            Empty or oversized expression selected for the partition.

        Notes
        -----
        The test checks representation bounds only and does not parse or judge
        the mathematical expression.
        """

        with pytest.raises(ValueError):
            TaggedDisplayMathRow(
                expression=expression,
                numbering=DisplayMathRowNumbering.SUPPRESSED,
            )

    def test__tagged_display_math_row__uses_code_point_bounds(self) -> None:
        """Verify the v2 text bound counts Unicode code points.

        Notes
        -----
        JSON Schema maxLength and Python ``len`` both count the 512 astral
        characters as 512 values. The test does not claim renderer support for
        arbitrary Unicode mathematical notation.
        """

        value: TaggedDisplayMath = TaggedDisplayMath(
            environment=DisplayMathEnvironment.EQUATION,
            rows=(self._tagged_row(),),
            notation=MathNotation.LATEX,
            math_profile_id="😀" * 512,
        )

        assert len(value.math_profile_id) == 512
        with pytest.raises(ValueError, match="exceeds 512"):
            TaggedDisplayMath(
                environment=DisplayMathEnvironment.EQUATION,
                rows=(self._tagged_row(),),
                notation=MathNotation.LATEX,
                math_profile_id="😀" * 513,
            )

    def test__tagged_display_math__rejects_empty_rows(self) -> None:
        """Verify every display contains represented row state.

        Notes
        -----
        Empty displays cannot delegate row discovery to a renderer or parser.
        """

        with pytest.raises(ValueError, match="must not be empty"):
            TaggedDisplayMath(
                environment=DisplayMathEnvironment.ALIGN,
                rows=(),
                notation=MathNotation.LATEX,
                math_profile_id="projectkoios-math-latex-v1",
            )

    def test__tagged_display_math__rejects_oversized_rows(self) -> None:
        """Verify display row cardinality is capped at 4,096 values.

        Notes
        -----
        Reusing one immutable suppressed row isolates tuple cardinality without
        introducing thousands of distinct semantic claims.
        """

        row: TaggedDisplayMathRow = TaggedDisplayMathRow(
            expression="a=b",
            numbering=DisplayMathRowNumbering.SUPPRESSED,
        )
        with pytest.raises(ValueError, match="exceeds 4096"):
            TaggedDisplayMath(
                environment=DisplayMathEnvironment.GATHER,
                rows=(row,) * 4097,
                notation=MathNotation.LATEX,
                math_profile_id="projectkoios-math-latex-v1",
            )

    def test__tagged_display_math__rejects_multirow_equation(self) -> None:
        """Verify the equation environment has exactly one semantic row.

        Notes
        -----
        Align and gather own multi-row state; equation cannot acquire it by
        expression parsing or positional inference.
        """

        with pytest.raises(ValueError, match="exactly one tagged row"):
            TaggedDisplayMath(
                environment=DisplayMathEnvironment.EQUATION,
                rows=(self._tagged_row(), self._tagged_row(visible_tag="2")),
                notation=MathNotation.LATEX,
                math_profile_id="projectkoios-math-latex-v1",
            )

    @pytest.mark.parametrize(
        "environment",
        (
            pytest.param(
                DisplayMathEnvironment.ALIGN,
                id="all-suppressed-align",
            ),
            pytest.param(
                DisplayMathEnvironment.GATHER,
                id="all-suppressed-gather",
            ),
        ),
    )
    def test__tagged_display_math__requires_represented_tagged_row(
        self,
        environment: DisplayMathEnvironment,
    ) -> None:
        """Verify every reviewed environment contains represented numbering.

        Parameters
        ----------
        environment
            Multi-row-capable environment selected for the rejection partition.

        Notes
        -----
        Suppressed rows remain valid beside independently tagged rows, but an
        all-suppressed display contradicts the reviewed v2 contract.
        """

        row: TaggedDisplayMathRow = TaggedDisplayMathRow(
            expression="a=b",
            numbering=DisplayMathRowNumbering.SUPPRESSED,
        )
        with pytest.raises(ValueError, match="at least one tagged row"):
            TaggedDisplayMath(
                environment=environment,
                rows=(row,),
                notation=MathNotation.LATEX,
                math_profile_id="projectkoios-math-latex-v1",
            )

    def test__tagged_display_math__requires_tagged_equation_row(self) -> None:
        """Verify an equation cannot represent one suppressed-only row.

        Notes
        -----
        Exact row cardinality alone is insufficient because a starred renderer
        must not invent the equation's required represented visible tag.
        """

        with pytest.raises(ValueError, match="exactly one tagged row"):
            TaggedDisplayMath(
                environment=DisplayMathEnvironment.EQUATION,
                rows=(
                    TaggedDisplayMathRow(
                        expression="a=b",
                        numbering=DisplayMathRowNumbering.SUPPRESSED,
                    ),
                ),
                notation=MathNotation.LATEX,
                math_profile_id="projectkoios-math-latex-v1",
            )

    def test__tagged_display_math__rejects_unknown_environment(self) -> None:
        """Verify runtime construction rejects values outside the closed enum.

        Notes
        -----
        The cast creates a static-analysis-only malformed caller value; the
        public constructor remains the exercised boundary.
        """

        with pytest.raises(TypeError, match="DisplayMathEnvironment"):
            TaggedDisplayMath(
                environment=cast(DisplayMathEnvironment, "matrix"),
                rows=(self._tagged_row(),),
                notation=MathNotation.LATEX,
                math_profile_id="projectkoios-math-latex-v1",
            )

    def test__tagged_display_math_row__rejects_unknown_numbering_mapping(
        self,
    ) -> None:
        """Verify row reconstruction rejects numbering outside the enum.

        Notes
        -----
        The fixed mapping is independent of serializer output and isolates the
        closed numbering vocabulary.
        """

        values: dict[str, SerializableValue] = {
            "type": "tagged_display_math_row",
            "expression": "a=b",
            "numbering": "automatic",
            "visible_tag": "1",
            "label": None,
        }

        with pytest.raises(ValueError, match="unsupported"):
            TaggedDisplayMathRow.from_mapping(values=values)

    def test__tagged_display_math__rejects_malformed_mapping(self) -> None:
        """Verify reconstruction rejects unknown fields and enum labels.

        Notes
        -----
        Exact fixed mappings are independent contract inputs rather than output
        copied from the serializer under test.
        """

        values: dict[str, SerializableValue] = {
            "type": "tagged_display_math",
            "environment": "matrix",
            "rows": [
                {
                    "type": "tagged_display_math_row",
                    "expression": "a=b",
                    "numbering": "tagged",
                    "visible_tag": "1",
                    "label": None,
                }
            ],
            "notation": "latex",
            "math_profile_id": "projectkoios-math-latex-v1",
            "source_references": [],
        }
        with pytest.raises(ValueError, match="unsupported"):
            TaggedDisplayMath.from_mapping(values=values)

        values["unexpected"] = True
        with pytest.raises(ValueError, match="fields do not match"):
            TaggedDisplayMath.from_mapping(values=values)

        del values["unexpected"]
        del values["rows"]
        with pytest.raises(ValueError, match="fields do not match"):
            TaggedDisplayMath.from_mapping(values=values)

    def test__proof_v2__round_trips_tagged_display_content(self) -> None:
        """Verify v2 proofs reconstruct exact tagged-display content.

        Notes
        -----
        Fixed proof identity, title, display value, and source reference are
        independent expectations. Passing does not establish proof validity.
        """

        source: SourceReference = self._source_reference()
        display: TaggedDisplayMath = TaggedDisplayMath(
            environment=DisplayMathEnvironment.EQUATION,
            rows=(self._tagged_row(),),
            notation=MathNotation.LATEX,
            math_profile_id="projectkoios-math-latex-v1",
            source_references=(source,),
        )
        value: ProofV2 = ProofV2(
            id="proof-v2",
            title="Proof v2",
            content=(display,),
            source_references=(source,),
        )
        wire: bytes = value.to_json()

        assert ProofV2.from_json(wire=wire) == value
        assert value.id == "proof-v2"
        assert value.title == "Proof v2"
        assert value.content == (display,)
        assert value.source_references == (source,)

    def test__proof_v2__rejects_v1_display_content(self) -> None:
        """Verify a v2 proof cannot contain legacy display state.

        Notes
        -----
        Exact annotated-union validation rejects the v1 record before owner
        correlation checks can reinterpret it.
        """

        with pytest.raises(TypeError, match="ProofV2.content"):
            ProofV2(
                id="mixed-proof",
                content=(  # type: ignore[arg-type]
                    DisplayMath(
                        expression="a=b",
                        notation=MathNotation.LATEX,
                        math_profile_id="projectkoios-math-latex-v1",
                    ),
                ),
            )

    def test__document_section_v2__rejects_v1_display(self) -> None:
        """Verify a v2 section cannot directly contain v1 display state.

        Notes
        -----
        The exact-type union rejects the legacy record despite both records
        representing display mathematics.
        """

        with pytest.raises(TypeError, match="DocumentSectionV2.content"):
            DocumentSectionV2(
                id="mixed-section",
                title="Mixed section",
                content=(  # type: ignore[arg-type]
                    DisplayMath(
                        expression="a=b",
                        notation=MathNotation.LATEX,
                        math_profile_id="projectkoios-math-latex-v1",
                    ),
                ),
            )

    def test__semantic_document_v2__round_trips_version_matched_state(
        self,
    ) -> None:
        """Verify the v2 root preserves exact sections and profile identity.

        Notes
        -----
        The fixed profile, discriminator, and section type are independent
        expectations. Round-trip equality alone is not treated as the oracle.
        """

        display: TaggedDisplayMath = TaggedDisplayMath(
            environment=DisplayMathEnvironment.EQUATION,
            rows=(self._tagged_row(),),
            notation=MathNotation.LATEX,
            math_profile_id="projectkoios-math-latex-v1",
        )
        nested: DocumentSectionV2 = DocumentSectionV2(
            id="nested-v2",
            title="Nested v2",
            content=(display,),
        )
        value: SemanticDocumentV2 = SemanticDocumentV2(
            id="document-v2",
            title="Document v2",
            sections=(
                DocumentSectionV2(
                    id="section-v2",
                    title="Section v2",
                    content=(nested,),
                ),
            ),
        )
        wire: bytes = value.to_json()
        represented: dict[str, object] = cast(
            dict[str, object],
            json.loads(wire),
        )

        assert SemanticDocumentV2.from_json(wire=wire) == value
        assert represented["profile_id"] == (
            "projectkoios.docs.semantic-document:v2"
        )
        assert represented["type"] == "semantic_document"

    def test__semantic_document_v2__rejects_v1_section(self) -> None:
        """Verify runtime composition cannot mix a v1 section into v2.

        Notes
        -----
        Exact-type rejection preserves profile-scoped unions even though v1
        and v2 sections share a wire discriminator.
        """

        with pytest.raises(TypeError, match="DocumentSectionV2"):
            SemanticDocumentV2(
                id="mixed",
                title="Mixed",
                sections=(  # type: ignore[arg-type]
                    DocumentSection(id="v1", title="V1"),
                ),
            )

    def test__semantic_document_v2_schema__accepts_representative_document(
        self,
    ) -> None:
        """Verify the generated schema accepts exact representative v2 state.

        Notes
        -----
        The independently constructed document contains a gather display and
        fixed profile identity. Schema acceptance establishes structural wire
        validity only; runtime correlations are tested separately.
        """

        represented: dict[str, object] = {
            "profile_id": "projectkoios.docs.semantic-document:v2",
            "type": "semantic_document",
            "id": "schema-document-v2",
            "title": "Schema document v2",
            "sections": [
                {
                    "id": "section-v2",
                    "title": "Section v2",
                    "bibliography": None,
                    "type": "document_section",
                    "content": [
                        {
                            "type": "tagged_display_math",
                            "environment": "gather",
                            "rows": [
                                {
                                    "type": "tagged_display_math_row",
                                    "expression": "a=b",
                                    "numbering": "suppressed",
                                    "visible_tag": None,
                                    "label": None,
                                },
                                {
                                    "type": "tagged_display_math_row",
                                    "expression": "c=d",
                                    "numbering": "tagged",
                                    "visible_tag": "G.2",
                                    "label": None,
                                },
                            ],
                            "notation": "latex",
                            "math_profile_id": "projectkoios-math-latex-v1",
                            "source_references": [],
                        }
                    ],
                    "source_references": [],
                }
            ],
        }
        validator: jsonschema.Draft202012Validator = (
            jsonschema.Draft202012Validator(
                schema=SemanticDocumentV2.json_schema()
            )
        )

        validator.validate(instance=represented)

    @pytest.mark.parametrize(
        ("field", "replacement"),
        (
            pytest.param(
                "profile_id",
                SemanticDocument.PROFILE_ID,
                id="v1-profile",
            ),
            pytest.param("type", "unknown", id="unknown-root-type"),
            pytest.param("unexpected", True, id="unknown-field"),
        ),
    )
    def test__semantic_document_v2_schema__rejects_malformed_root(
        self,
        field: str,
        replacement: object,
    ) -> None:
        """Verify the generated schema rejects malformed root mappings.

        Parameters
        ----------
        field
            Existing or unknown root field selected for the partition.
        replacement
            Invalid exact value assigned to ``field``.

        Notes
        -----
        The schema artifact enforces structural wire validity. Correlated row
        invariants remain runtime-owner checks by contract.
        """

        value: SemanticDocumentV2 = SemanticDocumentV2(
            id="document-v2",
            title="Document v2",
            sections=(self._section(),),
        )
        represented: dict[str, object] = cast(
            dict[str, object],
            json.loads(value.to_json()),
        )
        represented[field] = replacement
        validator: jsonschema.Draft202012Validator = (
            jsonschema.Draft202012Validator(
                schema=SemanticDocumentV2.json_schema()
            )
        )

        with pytest.raises(jsonschema.ValidationError):
            validator.validate(instance=represented)

    def test__semantic_document_v2_schema__rejects_missing_required_field(
        self,
    ) -> None:
        """Verify the generated v2 schema rejects an omitted root title.

        Notes
        -----
        The fixed mapping otherwise satisfies the minimal v2 document shape,
        isolating required-field enforcement as the rejection reason.
        """

        represented: dict[str, object] = {
            "profile_id": "projectkoios.docs.semantic-document:v2",
            "type": "semantic_document",
            "id": "missing-title",
            "sections": [
                {
                    "id": "section-v2",
                    "title": "Section v2",
                    "bibliography": None,
                    "type": "document_section",
                    "content": [],
                    "source_references": [],
                }
            ],
        }
        validator: jsonschema.Draft202012Validator = (
            jsonschema.Draft202012Validator(
                schema=SemanticDocumentV2.json_schema()
            )
        )

        with pytest.raises(jsonschema.ValidationError):
            validator.validate(instance=represented)

    def test__semantic_document_v2_schema__rejects_v1_display_content(
        self,
    ) -> None:
        """Verify the v2 schema rejects a nested v1 DisplayMath mapping.

        Notes
        -----
        The root retains a valid v2 profile so rejection is attributable to the
        version-mismatched nested display rather than a root discriminator.
        """

        value: SemanticDocumentV2 = SemanticDocumentV2(
            id="mixed-content",
            title="Mixed content",
            sections=(self._section(),),
        )
        represented: dict[str, object] = cast(
            dict[str, object],
            json.loads(value.to_json()),
        )
        sections: list[dict[str, object]] = cast(
            list[dict[str, object]],
            represented["sections"],
        )
        sections[0]["content"] = [
            {
                "type": "display_math",
                "expression": "a=b",
                "notation": "latex",
                "math_profile_id": "projectkoios-math-latex-v1",
                "label": None,
                "source_references": [],
            }
        ]
        validator: jsonschema.Draft202012Validator = (
            jsonschema.Draft202012Validator(
                schema=SemanticDocumentV2.json_schema()
            )
        )

        with pytest.raises(jsonschema.ValidationError):
            validator.validate(instance=represented)

    def test__semantic_transcript_v2__round_trips_complete_state(self) -> None:
        """Verify v2 transcripts preserve ordered provenance and identity.

        Notes
        -----
        Exact source-span order and profile identity are contract-derived
        expectations. Passing does not establish source completeness in fact.
        """

        source: SourceReference = self._source_reference()
        transcript: SemanticTranscriptV2 = SemanticTranscriptV2(
            id="transcript-v2",
            title="Transcript v2",
            sections=(self._section(),),
            source_identity=_SOURCE_ID,
            transcript_identity=_TRANSCRIPT_ID,
            provenance=(source,),
            source_span_ids=(_SPAN_ID,),
            complete=True,
        )
        wire: bytes = transcript.to_json()
        represented: dict[str, object] = cast(
            dict[str, object],
            json.loads(wire),
        )

        assert SemanticTranscriptV2.from_json(wire=wire) == transcript
        assert represented["profile_id"] == (
            "projectkoios.docs.semantic-transcript:v2"
        )
        assert represented["source_span_ids"] == [_SPAN_ID]

    def test__semantic_transcript_v2_schema__accepts_representative_transcript(
        self,
    ) -> None:
        """Verify the generated transcript schema accepts exact v2 state.

        Notes
        -----
        The fixed complete transcript proves structural schema admission only;
        it does not establish that represented source coverage is true.
        """

        represented: dict[str, object] = {
            "profile_id": "projectkoios.docs.semantic-transcript:v2",
            "type": "semantic_transcript",
            "id": "schema-transcript-v2",
            "title": "Schema transcript v2",
            "sections": [
                {
                    "id": "section-v2",
                    "title": "Section v2",
                    "bibliography": None,
                    "type": "document_section",
                    "content": [],
                    "source_references": [],
                }
            ],
            "source_identity": _SOURCE_ID,
            "transcript_identity": _TRANSCRIPT_ID,
            "provenance": [
                {
                    "type": "source_reference",
                    "source_identity": _SOURCE_ID,
                    "span_id": _SPAN_ID,
                }
            ],
            "source_span_ids": [_SPAN_ID],
            "complete": True,
            "limitations": [],
        }
        validator: jsonschema.Draft202012Validator = (
            jsonschema.Draft202012Validator(
                schema=SemanticTranscriptV2.json_schema()
            )
        )

        validator.validate(instance=represented)

    def test__semantic_transcript_v2__requires_limitations_when_incomplete(
        self,
    ) -> None:
        """Verify incomplete transcripts declare a diagnostic limitation.

        Notes
        -----
        The failure proves represented completeness policy only; it does not
        independently assess whether a complete claim is scientifically true.
        """

        source: SourceReference = self._source_reference()
        with pytest.raises(ValueError, match="must declare limitations"):
            SemanticTranscriptV2(
                id="incomplete",
                title="Incomplete",
                sections=(self._section(),),
                source_identity=_SOURCE_ID,
                transcript_identity=_TRANSCRIPT_ID,
                provenance=(source,),
                source_span_ids=(_SPAN_ID,),
                complete=False,
            )

    def test__semantic_transcript_v2__requires_matching_provenance_source(
        self,
    ) -> None:
        """Verify every provenance item belongs to the declared source.

        Notes
        -----
        A mismatched synthetic identity is the independent failure oracle.
        """

        with pytest.raises(ValueError, match="must match source_identity"):
            SemanticTranscriptV2(
                id="mismatched-source",
                title="Mismatched source",
                sections=(self._section(),),
                source_identity=_SOURCE_ID,
                transcript_identity=_TRANSCRIPT_ID,
                provenance=(
                    self._source_reference(
                        source_identity="source-document:other"
                    ),
                ),
                source_span_ids=(_SPAN_ID,),
                complete=True,
            )

    def test__semantic_transcript_v2__requires_distinct_identities(
        self,
    ) -> None:
        """Verify source and transcript identities cannot be equal.

        Notes
        -----
        The fixed equal identity is an independent correlation failure and does
        not rely on serialization or schema behavior.
        """

        source: SourceReference = self._source_reference()
        with pytest.raises(ValueError, match="must differ"):
            SemanticTranscriptV2(
                id="same-identity",
                title="Same identity",
                sections=(self._section(),),
                source_identity=_SOURCE_ID,
                transcript_identity=_SOURCE_ID,
                provenance=(source,),
                source_span_ids=(_SPAN_ID,),
                complete=True,
            )

    def test__semantic_transcript_v2__requires_exact_span_order(self) -> None:
        """Verify redundant span identities match ordered provenance exactly.

        Notes
        -----
        Deliberately reversed fixed span identities distinguish order checking
        from membership checking.
        """

        first: SourceReference = self._source_reference(span_id="span:first")
        second: SourceReference = self._source_reference(span_id="span:second")
        with pytest.raises(ValueError, match="exactly match ordered"):
            SemanticTranscriptV2(
                id="wrong-order",
                title="Wrong order",
                sections=(self._section(),),
                source_identity=_SOURCE_ID,
                transcript_identity=_TRANSCRIPT_ID,
                provenance=(first, second),
                source_span_ids=(second.span_id, first.span_id),
                complete=True,
            )

    def test__semantic_transcript_v2__requires_unique_span_identities(
        self,
    ) -> None:
        """Verify transcript provenance cannot repeat one represented span.

        Notes
        -----
        Both redundant span lists agree in order, isolating uniqueness as the
        exact rejected invariant.
        """

        first: SourceReference = self._source_reference(span_id="span:repeat")
        second: SourceReference = self._source_reference(span_id="span:repeat")
        with pytest.raises(ValueError, match="must be unique"):
            SemanticTranscriptV2(
                id="duplicate-spans",
                title="Duplicate spans",
                sections=(self._section(),),
                source_identity=_SOURCE_ID,
                transcript_identity=_TRANSCRIPT_ID,
                provenance=(first, second),
                source_span_ids=("span:repeat", "span:repeat"),
                complete=True,
            )

    def test__migration__preserves_every_represented_v1_field(self) -> None:
        """Verify explicit equation migration retains exact v1 state.

        Notes
        -----
        Fixed source, expression, notation, profile, label, and tag values are
        independent expectations. The test does not authorize bulk migration.
        """

        source: SourceReference = self._source_reference()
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

        assert migrated.environment is DisplayMathEnvironment.EQUATION
        assert len(migrated.rows) == 1
        migrated_row: TaggedDisplayMathRow = migrated.rows[0]
        assert migrated_row.expression == r"E=mc^2"
        assert migrated_row.numbering is DisplayMathRowNumbering.TAGGED
        assert migrated_row.visible_tag == "1.2"
        assert migrated_row.label == "eq:energy"
        assert migrated.notation is MathNotation.LATEX
        assert migrated.math_profile_id == "projectkoios-math-latex-v1"
        assert migrated.source_references == (source,)

    def test__migration__rejects_non_v1_value(self) -> None:
        """Verify migration accepts only an exact v1 DisplayMath value.

        Notes
        -----
        The static-analysis cast supplies a malformed caller value without
        introducing a second migration API or subclass behavior.
        """

        with pytest.raises(TypeError, match="exact v1 DisplayMath"):
            migrate_display_math_v1_to_v2(
                value=cast(DisplayMath, object()),
                environment=DisplayMathEnvironment.EQUATION,
                visible_tag="1",
            )

    def test__migration__rejects_multirow_environment(self) -> None:
        """Verify v1 migration cannot invent align or gather row state.

        Notes
        -----
        The explicit gather request is rejected because v1 represents no row
        boundaries; no expression parsing is attempted.
        """

        value: DisplayMath = DisplayMath(
            expression="a=b",
            notation=MathNotation.LATEX,
            math_profile_id="projectkoios-math-latex-v1",
        )
        with pytest.raises(ValueError, match="only the equation"):
            migrate_display_math_v1_to_v2(
                value=value,
                environment=DisplayMathEnvironment.GATHER,
                visible_tag="1",
            )

    def test__migration__rejects_unsafe_retained_label(self) -> None:
        """Verify migration fails closed when retained v1 state is unsafe.

        Notes
        -----
        The migration does not rewrite, sanitize, or silently drop the label;
        callers must resolve unavailable tagged state explicitly.
        """

        value: DisplayMath = DisplayMath(
            expression="a=b",
            notation=MathNotation.LATEX,
            math_profile_id="projectkoios-math-latex-v1",
            label="unsafe label",
        )
        with pytest.raises(ValueError, match="safe display identifier"):
            migrate_display_math_v1_to_v2(
                value=value,
                environment=DisplayMathEnvironment.EQUATION,
                visible_tag="1",
            )
