"""Software-verification evidence for semantic-document renderers.

The artifact owner is the in-distribution ``projectkoios.docs.renderers``
layer, including its abstract boundary, closed targets, Markdown renderer, and
LaTeX renderer. Tests use immutable synthetic semantic records and manually
specified exact presentation text or failure outcomes.

Notes
-----
Passing establishes deterministic behavior for the tested renderer subset. It
does not compile LaTeX, render Mermaid, create PDFs, publish output, or confirm
human presentation quality.
"""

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

# A fixed synthetic bibliography identity keeps citation resolution local and
# deterministic without using an external reference database.
_REFERENCE_ID: str = "reference:sha256:" + "1" * 64


class TestDocumentRenderers:
    """Own routine software evidence for the renderer artifact.

    Tests cover target identities, exact Markdown and LaTeX bytes, transcript
    consumption, the closed block union, source immutability, collision-safe
    Markdown fences, and fail-closed LaTeX verbatim handling.
    """

    @staticmethod
    def _document() -> SemanticDocument:
        """Return the independently specified renderer fixture.

        Returns
        -------
        SemanticDocument
            Document containing prose, inline and display mathematics,
            citation data, bibliography fields, and a titled section.

        Notes
        -----
        Fixture values are written independently of renderer output and serve
        as the source for exact expected presentation strings.
        """

        bibliography: Bibliography = Bibliography(
            entries=(
                BibliographyEntry(
                    id=_REFERENCE_ID,
                    citation_key="Key2024",
                    entry_type=BibliographyEntryType.ARTICLE,
                    fields=(
                        BibliographyEntryField(name="author", value="Author"),
                        BibliographyEntryField(name="title", value="Title"),
                        BibliographyEntryField(name="year", value="2024"),
                    ),
                ),
            )
        )
        paragraph: Paragraph = Paragraph(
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
        """Verify closed presentation targets and compatibility metadata.

        Both concrete renderers are exercised through the abstract public
        boundary. Exact enum identities, wire reconstruction, and canonical
        deprecation replacement strings form the independent oracle.

        Notes
        -----
        This test does not establish rendering output correctness.
        """

        markdown: DocumentRenderer[str] = MarkdownDocumentRenderer()
        latex: DocumentRenderer[str] = LatexDocumentRenderer()

        assert markdown.rendering_target() is DocumentRenderingTarget.MARKDOWN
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
        """Verify the exact portable Markdown presentation contract.

        The public renderer consumes the fixed semantic fixture. A manually
        maintained complete Markdown string is the byte-for-byte oracle, and
        exact source equality confirms that rendering does not mutate input.

        Notes
        -----
        The fixture covers the supported prose, math, citation, and bibliography
        path but does not claim visual equivalence across Markdown processors.
        """

        document: SemanticDocument = self._document()
        rendered: str = MarkdownDocumentRenderer().render(document=document)

        # The literal is maintained independently of renderer assembly logic;
        # exact whitespace and ordering are part of the presentation contract.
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
        """Verify the exact standalone LaTeX presentation contract.

        The public renderer consumes the fixed semantic fixture. A manually
        maintained complete LaTeX string is the byte-for-byte oracle, including
        prose escaping, opaque mathematics, citation, and bibliography syntax.

        Notes
        -----
        Passing does not compile the source or establish PDF appearance.
        """

        document: SemanticDocument = self._document()
        rendered: str = LatexDocumentRenderer().render(document=document)

        # The literal is maintained independently of renderer assembly logic;
        # exact escaping, environments, and ordering are contractual.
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
        """Verify transcript rendering preserves diagnostic identity.

        A complete transcript specialization is rendered through the public
        Markdown boundary. The expected title prefix and unchanged exact
        transcript type and identity are the acceptance oracle.

        Notes
        -----
        Renderability does not establish final-document composition or
        acceptance.
        """

        document: SemanticDocument = self._document()
        provenance: tuple[SourceReference, ...] = (
            SourceReference(
                source_identity="artifact:source",
                span_id="artifact:source:span:1",
            ),
        )
        transcript: SemanticTranscript = SemanticTranscript(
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
        """Verify both renderers cover the remaining closed block families.

        The synthetic document contains proofs, lists, tables, code, diagrams,
        canonical Task records, and graph edges. Independently selected required
        fragments must occur in both presentations.

        Notes
        -----
        Fragment checks establish dispatch coverage, while the dedicated prose
        tests own complete exact-output contracts.
        """

        paragraph: Paragraph = Paragraph(content=(Text(value="Item"),))
        source: TaskSourceMaterial = TaskSourceMaterial(
            source_id="requirements",
            role="requirements_source",
            repository_path="docs/requirements.md",
            sha256="2" * 64,
            byte_count=10,
        )
        task: DevelopmentTask = DevelopmentTask(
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
        document: SemanticDocument = SemanticDocument(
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

        # Required fragments provide a compact independent dispatch oracle;
        # complete byte contracts are owned by the focused renderer tests.
        expected: str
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
        """Verify collision-safe Markdown and fail-closed LaTeX verbatim.

        Source containing a Markdown fence must receive a longer delimiter.
        Source containing the unescapable LaTeX verbatim terminator must raise
        the exact owning ``ValueError`` diagnostic.

        Notes
        -----
        These cases cover delimiter safety, not arbitrary hostile LaTeX input.
        """

        markdown_document: SemanticDocument = SemanticDocument(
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
        latex_document: SemanticDocument = SemanticDocument(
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

        # The Markdown source contains the ordinary fence, while the LaTeX
        # source contains an unescapable environment terminator.
        assert "````text\n```\n````" in MarkdownDocumentRenderer().render(
            document=markdown_document
        )
        with pytest.raises(
            ValueError,
            match="verbatim source contains the environment terminator",
        ):
            LatexDocumentRenderer().render(document=latex_document)
