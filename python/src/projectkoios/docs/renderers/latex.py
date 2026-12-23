"""Deterministic LaTeX rendering for semantic documents."""

from __future__ import annotations

import re
from collections.abc import Mapping
from typing import cast

from projectkoios.docs.semantic.bibliographies.aggregator import (
    BibliographyAggregator,
)
from projectkoios.docs.semantic.bibliographies.bibliography import Bibliography
from projectkoios.docs.semantic.bibliographies.entry import BibliographyEntry
from projectkoios.docs.semantic.bibliographies.entry_field import (
    BibliographyEntryField,
)
from projectkoios.docs.semantic.blocks.code import CodeBlock
from projectkoios.docs.semantic.blocks.diagram import Diagram
from projectkoios.docs.semantic.blocks.display_math import DisplayMath
from projectkoios.docs.semantic.blocks.lists.bulleted import BulletedList
from projectkoios.docs.semantic.blocks.lists.numbered import NumberedList
from projectkoios.docs.semantic.blocks.paragraph import Paragraph
from projectkoios.docs.semantic.blocks.proof import Proof
from projectkoios.docs.semantic.blocks.proof_v2 import ProofV2
from projectkoios.docs.semantic.blocks.sections.section import DocumentSection
from projectkoios.docs.semantic.blocks.sections.section_v2 import (
    DocumentSectionV2,
)
from projectkoios.docs.semantic.blocks.table import Table
from projectkoios.docs.semantic.blocks.tagged_display_math import (
    DisplayMathEnvironment,
    DisplayMathRowNumbering,
    TaggedDisplayMath,
    TaggedDisplayMathRow,
)
from projectkoios.docs.semantic.citation import Citation
from projectkoios.docs.semantic.citation_item import CitationItem
from projectkoios.docs.semantic.document import SemanticDocument
from projectkoios.docs.semantic.document_v2 import SemanticDocumentV2
from projectkoios.docs.semantic.inline_math import InlineMath
from projectkoios.docs.semantic.math_notation import MathNotation
from projectkoios.docs.semantic.text import Text
from projectkoios.tasks.records import (
    DevelopmentTask,
    TaskDecompositionEdge,
    TaskDependencyEdge,
    TaskSourceMaterial,
)

from .base import DocumentRenderer, RenderableSemanticDocument
from .target import DocumentRenderingTarget

_LATEX_IDENTIFIER_PATTERN: re.Pattern[str] = re.compile(r"^[A-Za-z0-9_.:-]+$")


class LatexDocumentRenderer(DocumentRenderer[str]):
    """Render semantic documents as deterministic standalone LaTeX.

    Notes
    -----
    The renderer escapes prose, retains reviewed LaTeX mathematics as opaque
    expressions, and emits no filesystem, compiler, PDF, or publication side
    effects.
    """

    __slots__ = ()

    @classmethod
    def rendering_target(cls) -> DocumentRenderingTarget:
        """Return the LaTeX presentation target.

        Returns
        -------
        DocumentRenderingTarget
            :attr:`DocumentRenderingTarget.LATEX`.
        """

        return DocumentRenderingTarget.LATEX

    def render(self, *, document: RenderableSemanticDocument) -> str:
        """Render one semantic document without acquiring source authority.

        Parameters
        ----------
        document
            Authoritative semantic document or transcript specialization.

        Returns
        -------
        str
            Deterministic standalone LaTeX source ending with one newline.

        Raises
        ------
        TypeError
            If ``document`` or a closed semantic member has an unsupported
            runtime type.
        ValueError
            If identifiers, notation, or verbatim source cannot be represented
            safely in the supported LaTeX subset.
        """

        if not isinstance(document, (SemanticDocument, SemanticDocumentV2)):
            raise TypeError(
                "document must be a SemanticDocument or SemanticDocumentV2"
            )
        # Aggregate once so all citations resolve through a single stable
        # identity set and bibliography order.
        bibliography: Bibliography = BibliographyAggregator.aggregate(
            document=document
        )
        body: list[str] = [
            r"\documentclass{article}",
            r"\usepackage{amsmath}",
            r"\usepackage{amsthm}",
            r"\usepackage[T1]{fontenc}",
            r"\begin{document}",
            f"\\title{{{self._escape_text(value=document.title)}}}",
            r"\maketitle",
        ]
        body.extend(
            self._render_section(
                section=section,
                heading_level=1,
                bibliography=bibliography,
            )
            for section in document.sections
        )
        if bibliography.entries:
            body.append(self._render_bibliography(bibliography=bibliography))
        body.append(r"\end{document}")
        return "\n\n".join(block.rstrip() for block in body) + "\n"

    def _render_section(
        self,
        *,
        section: DocumentSection | DocumentSectionV2,
        heading_level: int,
        bibliography: Bibliography,
    ) -> str:
        """Render one recursive section and its descendants.

        Parameters
        ----------
        section
            Section to render.
        heading_level
            Requested semantic heading depth.
        bibliography
            Aggregated bibliography used for citation resolution.

        Returns
        -------
        str
            Rendered LaTeX section subtree.
        """

        command: str = self._heading_command(level=heading_level)
        blocks: list[str] = [
            f"\\{command}{{{self._escape_text(value=section.title)}}}"
        ]
        for item in section.content:
            if type(item) in (DocumentSection, DocumentSectionV2):
                blocks.append(
                    self._render_section(
                        section=cast(
                            DocumentSection | DocumentSectionV2,
                            item,
                        ),
                        heading_level=heading_level + 1,
                        bibliography=bibliography,
                    )
                )
            else:
                blocks.append(
                    self._render_block(
                        value=item,
                        bibliography=bibliography,
                    )
                )
        return "\n\n".join(block.rstrip() for block in blocks)

    def _render_block(
        self,
        *,
        value: object,
        bibliography: Bibliography,
    ) -> str:
        """Render one member of the closed section-content union.

        Parameters
        ----------
        value
            Concrete semantic block or canonical Task record.
        bibliography
            Aggregated bibliography used for citation resolution.

        Returns
        -------
        str
            LaTeX representation of ``value``.

        Raises
        ------
        TypeError
            If ``value`` is outside the closed supported union.
        """

        # Exact-type dispatch mirrors DocumentSection's closed runtime union.
        if type(value) is Paragraph:
            return self._render_paragraph(
                paragraph=value,
                bibliography=bibliography,
            )
        if type(value) is DisplayMath:
            return self._render_display_math(value=value)
        if type(value) is TaggedDisplayMath:
            return self._render_tagged_display_math(value=value)
        if type(value) is Proof:
            return self._render_proof(
                proof=value,
                bibliography=bibliography,
            )
        if type(value) is ProofV2:
            return self._render_proof_v2(
                proof=value,
                bibliography=bibliography,
            )
        if type(value) is BulletedList:
            return self._render_list(
                items=value.items,
                ordered=False,
                bibliography=bibliography,
            )
        if type(value) is NumberedList:
            return self._render_list(
                items=value.items,
                ordered=True,
                bibliography=bibliography,
            )
        if type(value) is Table:
            return self._render_table(table=value)
        if type(value) is CodeBlock:
            return self._render_verbatim(source=value.source)
        if type(value) is Diagram:
            return self._render_verbatim(source=value.source)
        if type(value) is TaskSourceMaterial:
            return self._escape_text(
                value=(
                    f"Requirements source {value.source_id}: "
                    f"{value.repository_path} ({value.sha256}, "
                    f"{value.byte_count} bytes)"
                )
            )
        if type(value) is DevelopmentTask:
            return self._render_task(task=value)
        if type(value) is TaskDecompositionEdge:
            return self._escape_text(
                value=(
                    f"{value.parent_task_id} contains {value.child_task_id}: "
                    f"{value.contribution}"
                )
            )
        if type(value) is TaskDependencyEdge:
            return self._escape_text(
                value=(
                    f"{value.prerequisite_task_id} output "
                    f"{value.prerequisite_output} is required by "
                    f"{value.dependent_task_id} input "
                    f"{value.dependent_input}: {value.rationale}"
                )
            )
        raise TypeError(f"unsupported LaTeX block: {type(value).__name__}")

    def _render_paragraph(
        self,
        *,
        paragraph: Paragraph,
        bibliography: Bibliography,
    ) -> str:
        """Render paragraph inline content in semantic order.

        Parameters
        ----------
        paragraph
            Paragraph whose inline union is rendered.
        bibliography
            Aggregated bibliography used for citation resolution.

        Returns
        -------
        str
            Concatenated escaped prose, mathematics, and citations.

        Raises
        ------
        TypeError
            If an inline value is outside the closed paragraph union.
        ValueError
            If inline mathematics does not use LaTeX notation.
        """

        parts: list[str] = []
        for item in paragraph.content:
            if type(item) is Text:
                parts.append(self._escape_text(value=item.value))
            elif type(item) is InlineMath:
                self._require_latex_math(notation=item.notation)
                parts.append(f"${item.expression}$")
            elif type(item) is Citation:
                parts.append(
                    self._render_citation(
                        citation=item,
                        bibliography=bibliography,
                    )
                )
            else:
                raise TypeError(
                    f"unsupported LaTeX inline value: {type(item).__name__}"
                )
        return "".join(parts)

    def _render_citation(
        self,
        *,
        citation: Citation,
        bibliography: Bibliography,
    ) -> str:
        """Render all items in one semantic citation.

        Parameters
        ----------
        citation
            Citation containing ordered bibliography references.
        bibliography
            Aggregated bibliography used for identity resolution.

        Returns
        -------
        str
            Concatenated LaTeX citation commands.
        """

        return "".join(
            self._render_citation_item(
                item=item,
                bibliography=bibliography,
            )
            for item in citation.items
        )

    def _render_citation_item(
        self,
        *,
        item: CitationItem,
        bibliography: Bibliography,
    ) -> str:
        """Render one citation item with optional locator and affixes.

        Parameters
        ----------
        item
            Citation item to resolve.
        bibliography
            Aggregated bibliography containing ``item.reference_id``.

        Returns
        -------
        str
            Escaped LaTeX citation command.

        Raises
        ------
        KeyError
            If the referenced bibliography identity is absent.
        ValueError
            If the citation key is not a safe LaTeX identifier.
        """

        entry: BibliographyEntry = bibliography.entry_by_id(
            entry_id=item.reference_id
        )
        citation_key: str = self._latex_identifier(
            value=entry.citation_key,
            label="bibliography citation key",
        )
        option: str = ""
        if item.locator is not None:
            option = (
                "["
                + self._escape_text(
                    value=f"{item.locator.kind} {item.locator.value}"
                )
                + "]"
            )
        return (
            self._escape_text(value=item.prefix or "")
            + f"\\cite{option}{{{citation_key}}}"
            + self._escape_text(value=item.suffix or "")
        )

    def _render_proof(
        self,
        *,
        proof: Proof,
        bibliography: Bibliography,
    ) -> str:
        """Render one proof environment and its closed content sequence.

        Parameters
        ----------
        proof
            Proof record to render.
        bibliography
            Aggregated bibliography used by proof paragraphs.

        Returns
        -------
        str
            LaTeX ``proof`` environment.

        Raises
        ------
        TypeError
            If proof content contains an unsupported value.
        ValueError
            If nested display mathematics cannot be represented safely.
        """

        title: str = self._escape_text(value=proof.title or "Proof")
        blocks: list[str] = [f"\\begin{{proof}}[{title}]"]
        for item in proof.content:
            if type(item) is Paragraph:
                blocks.append(
                    self._render_paragraph(
                        paragraph=item,
                        bibliography=bibliography,
                    )
                )
            elif type(item) is DisplayMath:
                blocks.append(self._render_display_math(value=item))
            else:
                raise TypeError("proof contains an unsupported value")
        blocks.append(r"\end{proof}")
        return "\n\n".join(blocks)

    def _render_proof_v2(
        self,
        *,
        proof: ProofV2,
        bibliography: Bibliography,
    ) -> str:
        """Render one v2 proof and its tagged-display content.

        Parameters
        ----------
        proof
            Version-two proof record to render.
        bibliography
            Aggregated bibliography used by proof paragraphs.

        Returns
        -------
        str
            LaTeX ``proof`` environment containing v2 display state.

        Raises
        ------
        TypeError
            If proof content contains an unsupported value.
        ValueError
            If tagged display mathematics cannot be represented safely.
        """

        title: str = self._escape_text(value=proof.title or "Proof")
        blocks: list[str] = [f"\\begin{{proof}}[{title}]"]
        for item in proof.content:
            if type(item) is Paragraph:
                blocks.append(
                    self._render_paragraph(
                        paragraph=item,
                        bibliography=bibliography,
                    )
                )
            elif type(item) is TaggedDisplayMath:
                blocks.append(self._render_tagged_display_math(value=item))
            else:
                raise TypeError("proof v2 contains an unsupported value")
        blocks.append(r"\end{proof}")
        return "\n\n".join(blocks)

    def _render_display_math(self, *, value: DisplayMath) -> str:
        """Render opaque display mathematics as an equation environment.

        Parameters
        ----------
        value
            Display-math record to render.

        Returns
        -------
        str
            LaTeX ``equation`` environment with an optional safe label.

        Raises
        ------
        ValueError
            If notation is not LaTeX or the label is unsafe.
        """

        self._require_latex_math(notation=value.notation)
        lines: list[str] = [r"\begin{equation}", value.expression]
        if value.label is not None:
            label: str = self._latex_identifier(
                value=value.label,
                label="display-math label",
            )
            lines.append(f"\\label{{{label}}}")
        lines.append(r"\end{equation}")
        return "\n".join(lines)

    def _render_tagged_display_math(
        self,
        *,
        value: TaggedDisplayMath,
    ) -> str:
        """Render explicit v2 rows in one starred equation-family environment.

        Parameters
        ----------
        value
            Tagged display whose environment and row state are authoritative.

        Returns
        -------
        str
            Starred LaTeX environment with only represented tags and labels.

        Raises
        ------
        TypeError
            If a row differs from the exact tagged-row runtime type.
        ValueError
            If notation, numbering state, or identifiers are unsupported.

        Notes
        -----
        Expression text is retained verbatim and is never parsed, split, or
        normalized. Structural row separators come only from represented rows.
        """

        self._require_latex_math(notation=value.notation)
        environments: dict[DisplayMathEnvironment, str] = {
            DisplayMathEnvironment.EQUATION: "equation*",
            DisplayMathEnvironment.ALIGN: "align*",
            DisplayMathEnvironment.GATHER: "gather*",
        }
        environment: str = environments[value.environment]
        rendered_rows: tuple[str, ...] = tuple(
            self._render_tagged_display_math_row(row=row) for row in value.rows
        )
        body: str = " \\\\\n".join(rendered_rows)
        return f"\\begin{{{environment}}}\n{body}\n\\end{{{environment}}}"

    def _render_tagged_display_math_row(
        self,
        *,
        row: TaggedDisplayMathRow,
    ) -> str:
        """Render one opaque row with its explicit numbering state.

        Parameters
        ----------
        row
            Exact represented tagged or suppressed row.

        Returns
        -------
        str
            Unchanged expression plus represented tag and optional label.

        Raises
        ------
        TypeError
            If ``row`` is not an exact :class:`TaggedDisplayMathRow`.
        ValueError
            If represented numbering state or identifiers are contradictory.
        """

        if type(row) is not TaggedDisplayMathRow:
            raise TypeError("tagged display rows must be TaggedDisplayMathRow")
        if row.numbering is DisplayMathRowNumbering.SUPPRESSED:
            if row.visible_tag is not None or row.label is not None:
                raise ValueError(
                    "suppressed tagged-display rows cannot emit tags or labels"
                )
            return row.expression
        if row.visible_tag is None:
            raise ValueError("tagged display rows must declare visible_tag")
        visible_tag: str = self._latex_identifier(
            value=row.visible_tag,
            label="tagged-display visible tag",
        )
        suffix: str = f" \\tag{{{visible_tag}}}"
        if row.label is not None:
            label: str = self._latex_identifier(
                value=row.label,
                label="tagged-display label",
            )
            suffix += f"\\label{{{label}}}"
        return row.expression + suffix

    def _render_list(
        self,
        *,
        items: tuple[Paragraph, ...],
        ordered: bool,
        bibliography: Bibliography,
    ) -> str:
        """Render paragraph items as a LaTeX list environment.

        Parameters
        ----------
        items
            Ordered paragraph items.
        ordered
            Whether to use ``enumerate`` instead of ``itemize``.
        bibliography
            Aggregated bibliography used by item citations.

        Returns
        -------
        str
            LaTeX list environment.
        """

        environment: str = "enumerate" if ordered else "itemize"
        lines: list[str] = [f"\\begin{{{environment}}}"]
        for item in items:
            rendered: str = self._render_paragraph(
                paragraph=item,
                bibliography=bibliography,
            )
            lines.append(f"\\item {rendered}")
        lines.append(f"\\end{{{environment}}}")
        return "\n".join(lines)

    def _render_table(self, *, table: Table) -> str:
        """Render a rectangular table as a left-aligned tabular environment.

        Parameters
        ----------
        table
            Validated rectangular semantic table.

        Returns
        -------
        str
            Escaped LaTeX ``tabular`` environment.
        """

        alignment: str = "l" * len(table.columns)
        lines: list[str] = [f"\\begin{{tabular}}{{{alignment}}}"]
        lines.append(
            " & ".join(
                self._escape_text(value=value) for value in table.columns
            )
            + r" \\"
        )
        lines.append(r"\hline")
        lines.extend(
            " & ".join(self._escape_text(value=value) for value in row.cells)
            + r" \\"
            for row in table.rows
        )
        lines.append(r"\end{tabular}")
        return "\n".join(lines)

    @staticmethod
    def _render_verbatim(*, source: str) -> str:
        """Render exact source text in a bounded verbatim environment.

        Parameters
        ----------
        source
            Exact code or diagram source.

        Returns
        -------
        str
            LaTeX ``verbatim`` environment.

        Raises
        ------
        ValueError
            If source contains the verbatim environment terminator.
        """

        # Standard verbatim has no escape for its own terminator; rejecting it
        # fails closed rather than emitting structurally invalid LaTeX.
        if r"\end{verbatim}" in source:
            raise ValueError(
                "verbatim source contains the environment terminator"
            )
        body: str = source if source.endswith("\n") else source + "\n"
        return "\\begin{verbatim}\n" + body + "\\end{verbatim}"

    def _render_task(self, *, task: DevelopmentTask) -> str:
        """Render one canonical development task as structured LaTeX.

        Parameters
        ----------
        task
            Canonical Task record to present.

        Returns
        -------
        str
            Escaped heading, objective, and itemized task fields.
        """

        title: str = self._escape_text(value=f"{task.task_id} — {task.title}")
        blocks: list[str] = [f"\\subsubsection*{{{title}}}"]
        blocks.append(self._escape_text(value=task.objective))
        fields: tuple[tuple[str, tuple[str, ...]], ...] = (
            ("Inputs", task.inputs),
            ("Outputs", task.outputs),
            ("Changes", task.changes),
            ("Acceptance", task.acceptance),
            ("Non-goals", task.non_goals),
        )
        for field_title, values in fields:
            items: str = "\n".join(
                f"\\item {self._escape_text(value=value)}" for value in values
            )
            blocks.append(
                f"\\textbf{{{field_title}}}\n"
                "\\begin{itemize}\n"
                f"{items}\n"
                "\\end{itemize}"
            )
        return "\n\n".join(blocks)

    def _render_bibliography(self, *, bibliography: Bibliography) -> str:
        """Render the aggregated bibliography in stable entry order.

        Parameters
        ----------
        bibliography
            Identity-consistent bibliography to present.

        Returns
        -------
        str
            LaTeX ``thebibliography`` environment.

        Raises
        ------
        ValueError
            If a citation key is not a safe LaTeX identifier.
        """

        lines: list[str] = [r"\begin{thebibliography}{99}"]
        for entry in bibliography.entries:
            citation_key: str = self._latex_identifier(
                value=entry.citation_key,
                label="bibliography citation key",
            )
            lines.append(
                f"\\bibitem{{{citation_key}}} "
                + self._escape_text(value=self._bibliography_entry(entry=entry))
            )
        lines.append(r"\end{thebibliography}")
        return "\n".join(lines)

    @staticmethod
    def _bibliography_entry(*, entry: BibliographyEntry) -> str:
        """Derive deterministic plain presentation text for one entry.

        Parameters
        ----------
        entry
            Bibliography entry to present.

        Returns
        -------
        str
            Selected conventional fields or the citation key fallback.
        """

        fields: Mapping[str, BibliographyEntryField] = entry.fields_by_name()
        values: tuple[str, ...] = tuple(
            fields[name].value
            for name in (
                "author",
                "editor",
                "title",
                "journaltitle",
                "booktitle",
                "publisher",
                "date",
                "year",
            )
            if name in fields
        )
        return ". ".join(values) if values else entry.citation_key

    @staticmethod
    def _heading_command(*, level: int) -> str:
        """Map semantic heading depth to a supported LaTeX command.

        Parameters
        ----------
        level
            One-based semantic heading depth.

        Returns
        -------
        str
            LaTeX sectioning command with depth clamped to supported bounds.
        """

        commands: tuple[str, ...] = (
            "section",
            "subsection",
            "subsubsection",
            "paragraph",
            "subparagraph",
        )
        return commands[min(max(level, 1), len(commands)) - 1]

    @staticmethod
    def _require_latex_math(*, notation: MathNotation) -> None:
        """Require opaque mathematics to declare LaTeX notation.

        Parameters
        ----------
        notation
            Notation declared by the semantic math record.

        Raises
        ------
        ValueError
            If the notation is not :attr:`MathNotation.LATEX`.
        """

        if notation is not MathNotation.LATEX:
            raise ValueError("LaTeX rendering requires LaTeX math notation")

    @staticmethod
    def _latex_identifier(*, value: str, label: str) -> str:
        """Validate one bounded LaTeX identifier token.

        Parameters
        ----------
        value
            Candidate identifier.
        label
            Diagnostic field label.

        Returns
        -------
        str
            Unchanged safe identifier.

        Raises
        ------
        ValueError
            If ``value`` contains unsupported identifier characters.
        """

        if _LATEX_IDENTIFIER_PATTERN.fullmatch(value) is None:
            raise ValueError(f"{label} is not a safe LaTeX identifier")
        return value

    @staticmethod
    def _escape_text(*, value: str) -> str:
        """Escape plain semantic text for LaTeX prose contexts.

        Parameters
        ----------
        value
            Plain Unicode semantic text.

        Returns
        -------
        str
            Text with LaTeX structural characters escaped.

        Notes
        -----
        This helper is not used for opaque mathematical or verbatim source.
        """

        replacements: dict[str, str] = {
            "\\": r"\textbackslash{}",
            "{": r"\{",
            "}": r"\}",
            "$": r"\$",
            "&": r"\&",
            "#": r"\#",
            "%": r"\%",
            "_": r"\_",
            "^": r"\textasciicircum{}",
            "~": r"\textasciitilde{}",
        }
        return "".join(
            replacements.get(character, character) for character in value
        )
