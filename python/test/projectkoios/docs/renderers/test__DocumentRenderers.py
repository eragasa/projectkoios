"""Class-owned evidence for semantic-document presentation renderers."""

from __future__ import annotations

import pytest
from projectkoios.docs._compatibility import document_surface_deprecation
from projectkoios.docs.latex.section import TexSection
from projectkoios.docs.md.section import MarkdownSection
from projectkoios.docs.renderers.base import DocumentRenderer
from projectkoios.docs.renderers.latex import LatexDocumentRenderer
from projectkoios.docs.renderers.markdown import MarkdownDocumentRenderer
from projectkoios.docs.renderers.target import DocumentRenderingTarget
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
from projectkoios.tasks.records import (
    DevelopmentTask,
    TaskDecompositionEdge,
    TaskDependencyEdge,
    TaskSourceBinding,
    TaskSourceMaterial,
)

_REFERENCE_ID = "reference:sha256:" + "1" * 64


class TestDocumentRenderers:
    """Own deterministic Markdown and LaTeX renderer evidence."""

    @staticmethod
    def _document() -> SemanticDocument:
        """Return one independently specified rendering fixture."""

        bibliography = Bibliography(
            entries=(
                BibliographyEntry(
                    id=_REFERENCE_ID,
                    citation_key="Key2024",
                    entry_type=BibliographyEntryType.ARTICLE,
                    fields=(
                        BibliographyEntryField(
                            name="author", value="Author"
                        ),
                        BibliographyEntryField(
                            name="title", value="Title"
                        ),
                        BibliographyEntryField(
                            name="year", value="2024"
                        ),
                    ),
                ),
            )
        )
        paragraph = Paragraph(
            content=(
                Text(value="Bound & "),
                InlineMath(
                    expression="x^2",
                    notation=MathNotation.LATEX,
                    math_profile_id="projectkoios-math-latex-v1",
                ),
                Text(value=" follows "),
                Citation(
                    items=(
                        CitationItem(
                            reference_id=_REFERENCE_ID,
                            locator=CitationLocator(
                                kind="page",
                                value="42",
                            ),
                            prefix="see ",
                            suffix=".",
                        ),
                    )
                ),
            )
        )
        return SemanticDocument(
            id="projectkoios.docs.renderer-fixture",
            title="Renderer & contract",
            sections=(
                DocumentSection(
                    id="result",
                    title="Result_1",
                    content=(
                        paragraph,
                        DisplayMath(
                            expression=r"x^2 \leq 4",
                            notation=MathNotation.LATEX,
                            math_profile_id="projectkoios-math-latex-v1",
                            label="bound",
                        ),
                    ),
                    bibliography=bibliography,
                ),
            ),
        )

    def test__rendering_targets__identify_in_distribution_targets(
        self,
    ) -> None:
        """Expose closed Markdown and LaTeX presentation targets."""

        markdown: DocumentRenderer[str] = MarkdownDocumentRenderer()
        latex: DocumentRenderer[str] = LatexDocumentRenderer()

        assert (
            markdown.rendering_target()
            is DocumentRenderingTarget.MARKDOWN
        )
        assert latex.rendering_target() is DocumentRenderingTarget.LATEX
        assert DocumentRenderingTarget.from_wire("markdown") is (
            DocumentRenderingTarget.MARKDOWN
        )
        assert document_surface_deprecation(class_type=MarkdownSection) == (
            "Use projectkoios.docs.renderers.markdown.MarkdownDocumentRenderer."
        )
        assert document_surface_deprecation(class_type=TexSection) == (
            "Use projectkoios.docs.renderers.latex.LatexDocumentRenderer."
        )

    def test__markdown_renderer__matches_exact_portable_presentation(
        self,
    ) -> None:
        """Render exact headings, math, citation footnotes, and references."""

        document: SemanticDocument = self._document()
        rendered: str = MarkdownDocumentRenderer().render(document=document)

        assert rendered == (
            "# Renderer & contract\n\n"
            "## Result_1\n\n"
            "Bound & $x^2$ follows see [^Key2024:page:42].\n\n"
            "$$\n"
            "x^2 \\leq 4\n"
            "$$ {#bound}\n\n"
            "## References\n"
            "[^Key2024:page:42]: Author. Title. 2024; page 42\n"
            "[^Key2024]: Author. Title. 2024\n"
        )
        assert document == self._document()

    def test__latex_renderer__matches_exact_standalone_presentation(
        self,
    ) -> None:
        """Render escaped prose, opaque math, citations, and bibliography."""

        document: SemanticDocument = self._document()
        rendered: str = LatexDocumentRenderer().render(document=document)

        assert rendered == (
            "\\documentclass{article}\n\n"
            "\\usepackage{amsmath}\n\n"
            "\\usepackage{amsthm}\n\n"
            "\\usepackage[T1]{fontenc}\n\n"
            "\\begin{document}\n\n"
            "\\title{Renderer \\& contract}\n\n"
            "\\maketitle\n\n"
            "\\section{Result\\_1}\n\n"
            "Bound \\& $x^2$ follows see \\cite[page 42]{Key2024}.\n\n"
            "\\begin{equation}\n"
            "x^2 \\leq 4\n"
            "\\label{bound}\n"
            "\\end{equation}\n\n"
            "\\begin{thebibliography}{99}\n"
            "\\bibitem{Key2024} Author. Title. 2024\n"
            "\\end{thebibliography}\n\n"
            "\\end{document}\n"
        )
        assert document == self._document()

    def test__transcript_rendering__retains_diagnostic_identity(self) -> None:
        """Render a transcript without converting it into a final document."""

        document: SemanticDocument = self._document()
        provenance = (
            SourceReference(
                source_identity="artifact:source",
                span_id="artifact:source:span:1",
            ),
        )
        transcript = SemanticTranscript(
            id=document.id,
            title=document.title,
            sections=document.sections,
            source_identity="artifact:source",
            transcript_identity="artifact:transcript",
            provenance=provenance,
            source_span_ids=tuple(item.span_id for item in provenance),
            complete=True,
        )

        rendered: str = MarkdownDocumentRenderer().render(document=transcript)

        assert rendered.startswith("# Renderer & contract\n")
        assert type(transcript) is SemanticTranscript
        assert transcript.transcript_identity == "artifact:transcript"

    def test__block_rendering__covers_closed_semantic_union(self) -> None:
        """Render remaining block families through both target boundaries."""

        paragraph = Paragraph(content=(Text(value="Item"),))
        source = TaskSourceMaterial(
            source_id="requirements",
            role="requirements_source",
            repository_path="docs/requirements.md",
            sha256="2" * 64,
            byte_count=10,
        )
        task = DevelopmentTask(
            task_id="render-document",
            title="Render document",
            objective="Derive presentations.",
            inputs=("semantic document",),
            outputs=("rendered text",),
            acceptance=("Both targets are deterministic.",),
            non_goals=("Publish output.",),
            changes=("Render the document.",),
            value="presentation",
            estimated_size="small",
            source_bindings=(
                TaskSourceBinding(
                    source_id=source.source_id,
                    source_label="Requirements",
                ),
            ),
        )
        document = SemanticDocument(
            id="projectkoios.docs.renderer-blocks",
            title="Blocks",
            sections=(
                DocumentSection(
                    id="blocks",
                    title="Blocks",
                    content=(
                        Proof(id="proof", content=(paragraph,)),
                        BulletedList(items=(paragraph,)),
                        NumberedList(items=(paragraph,)),
                        Table(
                            columns=("Name",),
                            rows=(TableRow(cells=("Value",)),),
                        ),
                        CodeBlock(source="value", language="text"),
                        Diagram(
                            source="flowchart TD\n    A --> B",
                            notation=DiagramNotation.MERMAID,
                        ),
                        source,
                        task,
                        TaskDecompositionEdge(
                            parent_task_id="render-document",
                            child_task_id="render-markdown",
                            contribution="Provides Markdown.",
                        ),
                        TaskDependencyEdge(
                            prerequisite_task_id="render-markdown",
                            prerequisite_output="markdown",
                            dependent_task_id="render-document",
                            dependent_input="semantic document",
                            rationale=(
                                "The document records its presentation."
                            ),
                        ),
                    ),
                ),
            ),
        )

        markdown: str = MarkdownDocumentRenderer().render(document=document)
        latex: str = LatexDocumentRenderer().render(document=document)

        for expected in (
            "**Proof.**",
            "- Item",
            "1. Item",
            "| Name |",
            "```text",
            "```mermaid",
            "Requirements source `requirements`",
            "### `render-document` — Render document",
            "`render-document` contains `render-markdown`",
            "`render-markdown` output `markdown` is required by",
        ):
            assert expected in markdown
        for expected in (
            r"\begin{proof}[Proof]",
            r"\begin{itemize}",
            r"\begin{enumerate}",
            r"\begin{tabular}{l}",
            r"\begin{verbatim}",
            r"\subsubsection*{render-document — Render document}",
            "render-document contains render-markdown",
            "render-markdown output markdown is required by",
        ):
            assert expected in latex

    def test__code_rendering__is_collision_safe_and_fail_closed(self) -> None:
        """Use safe Markdown fences and reject LaTeX verbatim termination."""

        markdown_document = SemanticDocument(
            id="projectkoios.docs.renderer-code",
            title="Code",
            sections=(
                DocumentSection(
                    id="code",
                    title="Code",
                    content=(CodeBlock(source="```", language="text"),),
                ),
            ),
        )
        latex_document = SemanticDocument(
            id="projectkoios.docs.renderer-invalid-verbatim",
            title="Code",
            sections=(
                DocumentSection(
                    id="code",
                    title="Code",
                    content=(CodeBlock(source=r"\end{verbatim}"),),
                ),
            ),
        )

        assert "````text\n```\n````" in MarkdownDocumentRenderer().render(
            document=markdown_document
        )
        with pytest.raises(
            ValueError,
            match="verbatim source contains the environment terminator",
        ):
            LatexDocumentRenderer().render(document=latex_document)
