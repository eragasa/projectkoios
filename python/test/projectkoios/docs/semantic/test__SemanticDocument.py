"""Class-owned evidence for the canonical semantic-document algebra."""

from __future__ import annotations

import json

import jsonschema
import pytest
from projectkoios.docs._compatibility import document_surface_deprecation
from projectkoios.docs.paragraph import Paragraph as LegacyParagraph
from projectkoios.docs.semantic.bibliographies.aggregator import (
    BibliographyAggregator,
)
from projectkoios.docs.semantic.bibliographies.bibliography import Bibliography
from projectkoios.docs.semantic.bibliographies.entry import BibliographyEntry
from projectkoios.docs.semantic.bibliographies.entry_field import (
    BibliographyEntryField,
)
from projectkoios.docs.semantic.bibliographies.type import BibliographyEntryType
from projectkoios.docs.semantic.blocks.code import CodeBlock
from projectkoios.docs.semantic.blocks.diagram import Diagram, DiagramNotation
from projectkoios.docs.semantic.blocks.display_math import DisplayMath
from projectkoios.docs.semantic.blocks.lists.bulleted import BulletedList
from projectkoios.docs.semantic.blocks.lists.numbered import NumberedList
from projectkoios.docs.semantic.blocks.paragraph import Paragraph
from projectkoios.docs.semantic.blocks.proof import Proof
from projectkoios.docs.semantic.blocks.sections.section import DocumentSection
from projectkoios.docs.semantic.blocks.table import Table, TableRow
from projectkoios.docs.semantic.citation import Citation
from projectkoios.docs.semantic.citation_item import CitationItem
from projectkoios.docs.semantic.citation_locator import CitationLocator
from projectkoios.docs.semantic.document import SemanticDocument
from projectkoios.docs.semantic.inline_math import InlineMath
from projectkoios.docs.semantic.math_notation import MathNotation
from projectkoios.docs.semantic.source_reference import SourceReference
from projectkoios.docs.semantic.text import Text
from projectkoios.docs.semantic.transcript import SemanticTranscript
from projectkoios.tasks.docs.index import (
    DevelopmentTask as LegacyDevelopmentTask,
)
from projectkoios.tasks.records import (
    DevelopmentTask,
    TaskDecompositionEdge,
    TaskDependencyEdge,
    TaskSourceBinding,
    TaskSourceMaterial,
)

_REFERENCE_ID = "reference:sha256:" + "1" * 64
_SOURCE_ID = "source-document:sha256:" + "2" * 64


class TestSemanticDocument:
    """Own semantic-document construction and interoperability evidence."""

    @staticmethod
    def _source_reference() -> SourceReference:
        """Return one exact opaque source-span reference."""

        return SourceReference(
            source_identity=_SOURCE_ID,
            span_id="reference-evidence-span:sha256:" + "3" * 64,
        )

    @classmethod
    def _bibliography(cls) -> Bibliography:
        """Return one complete bibliography fixture."""

        return Bibliography(
            entries=(
                BibliographyEntry(
                    id=_REFERENCE_ID,
                    citation_key="Higham1950",
                    entry_type=BibliographyEntryType.ARTICLE,
                    fields=(
                        BibliographyEntryField(
                            name="author",
                            value="Higham, N. J.",
                        ),
                        BibliographyEntryField(
                            name="title",
                            value="A matrix result",
                        ),
                    ),
                ),
            )
        )

    @classmethod
    def _document(cls) -> SemanticDocument:
        """Return one representative closed semantic document."""

        source: SourceReference = cls._source_reference()
        citation = Citation(
            items=(
                CitationItem(
                    reference_id=_REFERENCE_ID,
                    locator=CitationLocator(kind="page", value="42"),
                ),
            ),
            source_references=(source,),
        )
        paragraph = Paragraph(
            content=(
                Text(value="The bound follows from "),
                citation,
                InlineMath(
                    expression=r"A^*A",
                    notation=MathNotation.LATEX,
                    math_profile_id="projectkoios-math-latex-v1",
                    source_references=(source,),
                ),
            ),
            source_references=(source,),
        )
        equation = DisplayMath(
            expression=r"\sum_i |\lambda_i-\mu_i|^2 \leq \lVert A-B\rVert_F^2",
            notation=MathNotation.LATEX,
            math_profile_id="projectkoios-math-latex-v1",
            label="hoffman-wielandt-bound",
            source_references=(source,),
        )
        proof = Proof(
            id="hoffman-wielandt-proof",
            content=(paragraph, equation),
            source_references=(source,),
        )
        return SemanticDocument(
            id="projectkoios.docs.semantic-example",
            title="Semantic document fixture",
            sections=(
                DocumentSection(
                    id="result",
                    title="Result",
                    content=(paragraph, proof),
                    bibliography=cls._bibliography(),
                    source_references=(source,),
                ),
            ),
        )

    @staticmethod
    def _task_content() -> tuple[
        TaskSourceMaterial,
        DevelopmentTask,
        TaskDecompositionEdge,
        TaskDependencyEdge,
    ]:
        """Return canonical Task-owned records for document composition."""

        source = TaskSourceMaterial(
            source_id="semantic-document-requirements",
            role="requirements_source",
            repository_path="docs/requirements/semantic-documents.md",
            sha256="4" * 64,
            byte_count=1024,
        )
        task = DevelopmentTask(
            task_id="compose-semantic-document",
            title="Compose a semantic document",
            objective="Produce one renderer-neutral semantic result.",
            inputs=("semantic transcript",),
            outputs=("semantic document",),
            acceptance=("The result round trips exactly.",),
            non_goals=("Render a publication.",),
            changes=("Compose canonical semantic nodes.",),
            value="semantic-document",
            estimated_size="small",
            source_bindings=(
                TaskSourceBinding(
                    source_id=source.source_id,
                    source_label="Semantic document requirements",
                ),
            ),
        )
        decomposition = TaskDecompositionEdge(
            parent_task_id="compose-semantic-document",
            child_task_id="compose-semantic-document-section",
            contribution="Provides one recursive section.",
        )
        dependency = TaskDependencyEdge(
            prerequisite_task_id="compose-semantic-document-section",
            prerequisite_output="semantic section",
            dependent_task_id="compose-semantic-document",
            dependent_input="semantic transcript",
            rationale="Document composition consumes section results.",
        )
        return source, task, decomposition, dependency

    def test__typed_serialization__round_trips_without_tuple_tags(self) -> None:
        """Round-trip the closed tree through public typed serialization."""

        value: SemanticDocument = self._document()
        wire: bytes = value.to_json()
        represented: object = json.loads(wire)

        assert isinstance(represented, dict)
        assert represented["profile_id"] == SemanticDocument.PROFILE_ID
        assert (
            SemanticDocument.document_profile_id()
            == SemanticDocument.PROFILE_ID
        )
        assert isinstance(represented["sections"], list)
        assert "__projectkoios_type__" not in represented
        assert SemanticDocument.from_dict(value.to_dict()) == value
        assert SemanticDocument.from_json(wire) == value
        assert value.to_json() == wire

    def test__model_first_schema__validates_exact_serialized_shape(
        self,
    ) -> None:
        """Use DataObject model authority for the exact wire representation."""

        value: SemanticDocument = self._document()
        schema: dict[str, object] = SemanticDocument.json_schema()
        represented: object = json.loads(value.to_json())

        jsonschema.Draft202012Validator.check_schema(schema)
        jsonschema.validate(represented, schema)
        assert SemanticDocument.json_schema() == schema
        assert schema["$id"] == SemanticDocument.SCHEMA_ID

        assert isinstance(represented, dict)
        represented["unexpected"] = True
        with pytest.raises(jsonschema.ValidationError):
            jsonschema.validate(represented, schema)

        represented.pop("unexpected")
        represented["title"] = "   "
        with pytest.raises(jsonschema.ValidationError):
            jsonschema.validate(represented, schema)

    def test__task_content__uses_canonical_task_authority(self) -> None:
        """Compose Task-owned records without a duplicate docs Task model."""

        source, task, decomposition, dependency = self._task_content()
        value = SemanticDocument(
            id="projectkoios.docs.task-content",
            title="Task content",
            sections=(
                DocumentSection(
                    id="tasks",
                    title="Tasks",
                    content=(source, task, decomposition, dependency),
                ),
            ),
        )

        reconstructed = SemanticDocument.from_json(value.to_json())

        assert reconstructed == value
        assert type(reconstructed.sections[0].content[0]) is TaskSourceMaterial
        assert type(reconstructed.sections[0].content[1]) is DevelopmentTask
        assert type(reconstructed.sections[0].content[2]) is (
            TaskDecompositionEdge
        )
        assert type(reconstructed.sections[0].content[3]) is TaskDependencyEdge
        assert LegacyDevelopmentTask is DevelopmentTask
        jsonschema.validate(
            json.loads(value.to_json()),
            SemanticDocument.json_schema(),
        )

    def test__remaining_block_algebra__round_trips_exact_types(self) -> None:
        """Exercise every non-prose block union through the public boundary."""

        paragraph = Paragraph(content=(Text(value="One item."),))
        value = SemanticDocument(
            id="projectkoios.docs.block-algebra",
            title="Block algebra",
            sections=(
                DocumentSection(
                    id="blocks",
                    title="Blocks",
                    content=(
                        CodeBlock(source="print('value')", language="python"),
                        Diagram(
                            source="flowchart TD\n    A --> B",
                            notation=DiagramNotation.MERMAID,
                        ),
                        BulletedList(items=(paragraph,)),
                        NumberedList(items=(paragraph,)),
                        Table(
                            columns=("Name", "Value"),
                            rows=(TableRow(cells=("alpha", "beta")),),
                        ),
                    ),
                ),
            ),
        )

        reconstructed = SemanticDocument.from_json(value.to_json())
        content = reconstructed.sections[0].content

        assert tuple(type(item) for item in content) == (
            CodeBlock,
            Diagram,
            BulletedList,
            NumberedList,
            Table,
        )
        assert reconstructed == value
        jsonschema.validate(
            json.loads(value.to_json()),
            SemanticDocument.json_schema(),
        )

    def test__semantic_transcript__specializes_without_mutating_document(
        self,
    ) -> None:
        """Allow an owner profile while retaining base document invariants."""

        base: SemanticDocument = self._document()
        provenance: tuple[SourceReference, ...] = (self._source_reference(),)
        transcript = SemanticTranscript(
            id=base.id,
            title=base.title,
            sections=base.sections,
            source_identity=_SOURCE_ID,
            transcript_identity="artifact:semantic-transcript",
            provenance=provenance,
            source_span_ids=tuple(item.span_id for item in provenance),
            complete=False,
            limitations=("Reading order remains provisional.",),
        )

        assert isinstance(transcript, SemanticDocument)
        assert SemanticTranscript.from_json(transcript.to_json()) == transcript
        assert type(base) is SemanticDocument
        assert base != transcript
        jsonschema.validate(
            json.loads(transcript.to_json()),
            SemanticTranscript.json_schema(),
        )

    def test__semantic_document__owns_no_rendering_effect(self) -> None:
        """Keep rendering and upstream extraction outside semantic records."""

        value: SemanticDocument = self._document()

        assert not hasattr(value, "to_md")
        assert not hasattr(value, "to_tex")
        assert not hasattr(value, "to_pdf")
        assert not hasattr(value, "extract")

    def test__bibliography_aggregation__deduplicates_exact_identity(
        self,
    ) -> None:
        """Aggregate recursive local bibliographies without mutating input."""

        value: SemanticDocument = self._document()

        aggregated: Bibliography = BibliographyAggregator.aggregate(
            document=value
        )

        assert aggregated == self._bibliography()
        assert aggregated.entries_by_citation_key()["Higham1950"] == (
            aggregated.entries[0]
        )
        assert Bibliography().with_entry(entry=aggregated.entries[0]) == (
            aggregated
        )
        assert value.sections[0].bibliography == self._bibliography()

    def test__compatibility_surface__carries_deprecation_metadata(self) -> None:
        """Retain legacy construction only as an explicit deprecated surface."""

        assert (
            document_surface_deprecation(class_type=LegacyParagraph)
            == "Use projectkoios.docs.semantic.blocks.paragraph.Paragraph."
        )
        assert LegacyParagraph(parts=("legacy paragraph",)).parts == (
            "legacy paragraph",
        )

    def test__invalid_correlations__fail_at_the_owning_record(self) -> None:
        """Reject duplicate citations and invalid transcript limitations."""

        item = CitationItem(reference_id=_REFERENCE_ID)
        with pytest.raises(ValueError, match="must be unique"):
            Citation(items=(item, item))

        base: SemanticDocument = self._document()
        provenance: tuple[SourceReference, ...] = (self._source_reference(),)
        mismatched_provenance = (
            SourceReference(
                source_identity="source-document:other",
                span_id=provenance[0].span_id,
            ),
        )
        with pytest.raises(
            ValueError,
            match="provenance source identities must match",
        ):
            SemanticTranscript(
                id=base.id,
                title=base.title,
                sections=base.sections,
                source_identity=_SOURCE_ID,
                transcript_identity="artifact:transcript",
                provenance=mismatched_provenance,
                source_span_ids=tuple(
                    item.span_id for item in mismatched_provenance
                ),
                complete=True,
            )

        with pytest.raises(ValueError, match="must declare limitations"):
            SemanticTranscript(
                id=base.id,
                title=base.title,
                sections=base.sections,
                source_identity=_SOURCE_ID,
                transcript_identity="artifact:transcript",
                provenance=provenance,
                source_span_ids=tuple(item.span_id for item in provenance),
                complete=False,
            )
