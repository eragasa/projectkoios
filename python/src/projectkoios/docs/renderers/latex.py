"""Deterministic LaTeX rendering for semantic documents."""

from __future__ import annotations

import re

from projectkoios.docs.semantic.bibliographies.bibliography import Bibliography
from projectkoios.docs.semantic.bibliographies.entry import BibliographyEntry
from projectkoios.docs.semantic.citation import Citation
from projectkoios.docs.semantic.citation_item import CitationItem
from projectkoios.docs.semantic.display_math import DisplayMath
from projectkoios.docs.semantic.documents.bibliographies.aggregator import (
    BibliographyAggregator,
)
from projectkoios.docs.semantic.documents.blocks.code import CodeBlock
from projectkoios.docs.semantic.documents.diagrams.diagram import Diagram
from projectkoios.docs.semantic.documents.document import SemanticDocument
from projectkoios.docs.semantic.documents.lists.bulleted import BulletedList
from projectkoios.docs.semantic.documents.lists.numbered import NumberedList
from projectkoios.docs.semantic.documents.sections.section import (
    DocumentSection,
)
from projectkoios.docs.semantic.documents.tables.table import Table
from projectkoios.docs.semantic.inline_math import InlineMath
from projectkoios.docs.semantic.math_notation import MathNotation
from projectkoios.docs.semantic.paragraph import Paragraph
from projectkoios.docs.semantic.proofs.proof import Proof
from projectkoios.docs.semantic.text import Text
from projectkoios.tasks.records import (
    DevelopmentTask,
    TaskDecompositionEdge,
    TaskDependencyEdge,
    TaskSourceMaterial,
)

from .base import DocumentRenderer
from .type import DocumentRendererType

_LATEX_IDENTIFIER_PATTERN = re.compile(r"^[A-Za-z0-9_.:-]+$")


class LatexDocumentRenderer(DocumentRenderer[str]):
    """Render semantic documents as deterministic standalone LaTeX."""

    __slots__ = ()

    @classmethod
    def renderer_type(cls) -> DocumentRendererType:
        """Return the LaTeX rendering target."""

        return DocumentRendererType.LATEX

    def render(self, *, document: SemanticDocument) -> str:
        """Render one semantic document without acquiring source authority."""

        if not isinstance(document, SemanticDocument):
            raise TypeError("document must be a SemanticDocument")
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
        section: DocumentSection,
        heading_level: int,
        bibliography: Bibliography,
    ) -> str:
        command: str = self._heading_command(level=heading_level)
        blocks: list[str] = [
            f"\\{command}{{{self._escape_text(value=section.title)}}}"
        ]
        for item in section.content:
            if type(item) is DocumentSection:
                blocks.append(
                    self._render_section(
                        section=item,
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
        if type(value) is Paragraph:
            return self._render_paragraph(
                paragraph=value,
                bibliography=bibliography,
            )
        if type(value) is DisplayMath:
            return self._render_display_math(value=value)
        if type(value) is Proof:
            return self._render_proof(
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
        entry: BibliographyEntry = bibliography.entry_by_id(
            entry_id=item.reference_id
        )
        citekey: str = self._latex_identifier(
            value=entry.citekey,
            label="bibliography citekey",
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
            + f"\\cite{option}{{{citekey}}}"
            + self._escape_text(value=item.suffix or "")
        )

    def _render_proof(
        self,
        *,
        proof: Proof,
        bibliography: Bibliography,
    ) -> str:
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

    def _render_display_math(self, *, value: DisplayMath) -> str:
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

    def _render_list(
        self,
        *,
        items: tuple[Paragraph, ...],
        ordered: bool,
        bibliography: Bibliography,
    ) -> str:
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
        if r"\end{verbatim}" in source:
            raise ValueError(
                "verbatim source contains the environment terminator"
            )
        body: str = source if source.endswith("\n") else source + "\n"
        return "\\begin{verbatim}\n" + body + "\\end{verbatim}"

    def _render_task(self, *, task: DevelopmentTask) -> str:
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
        lines: list[str] = [r"\begin{thebibliography}{99}"]
        for entry in bibliography.entries:
            citekey: str = self._latex_identifier(
                value=entry.citekey,
                label="bibliography citekey",
            )
            lines.append(
                f"\\bibitem{{{citekey}}} "
                + self._escape_text(value=self._bibliography_entry(entry=entry))
            )
        lines.append(r"\end{thebibliography}")
        return "\n".join(lines)

    @staticmethod
    def _bibliography_entry(*, entry: BibliographyEntry) -> str:
        fields = entry.fields_by_name()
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
        return ". ".join(values) if values else entry.citekey

    @staticmethod
    def _heading_command(*, level: int) -> str:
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
        if notation is not MathNotation.LATEX:
            raise ValueError("LaTeX rendering requires LaTeX math notation")

    @staticmethod
    def _latex_identifier(*, value: str, label: str) -> str:
        if _LATEX_IDENTIFIER_PATTERN.fullmatch(value) is None:
            raise ValueError(f"{label} is not a safe LaTeX identifier")
        return value

    @staticmethod
    def _escape_text(*, value: str) -> str:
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
