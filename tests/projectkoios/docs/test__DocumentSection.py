"""Class-owned contracts for universal recursive ``DocumentSection`` values.

These routine software-verification tests establish semantic component order,
recursive nesting, and deterministic Markdown and LaTeX specialization. They do
not establish family-specific document schema conformance.
"""

from __future__ import annotations

from projectkoios.base import DataObjectModel
from projectkoios.docs.code import CodeBlock
from projectkoios.docs.diagrams import MermaidDiagram
from projectkoios.docs.equation import Equation
from projectkoios.docs.latex.section import TexSection
from projectkoios.docs.lists.bulleted import BulletedList
from projectkoios.docs.lists.numbered import NumberedList
from projectkoios.docs.md.section import MarkdownSection
from projectkoios.docs.paragraph import Paragraph
from projectkoios.docs.section import DocumentSection
from projectkoios.docs.tables import (
    Table,
    TableCell,
    TableColumn,
    TableRow,
)
from projectkoios.serialization.lists import DataList


class TestDocumentSection:
    """Own recursion and universal component rendering evidence."""

    def test__specialization__preserves_nested_component_order(self) -> None:
        """Retain recursive paragraphs, lists, equations, code, and sections.

        Exact Markdown and LaTeX strings are independent order and rendering
        oracles. Passing does not establish the semantics of prose, equations,
        or represented source code.
        """

        subsection: DocumentSection = DocumentSection(
            title="Nested",
            content=(Paragraph(parts=("Inline $k^2$ text.",)),),
        )
        section: DocumentSection = DocumentSection(
            title="Methods",
            content=(
                Paragraph(parts=("Introductory prose.",)),
                BulletedList(
                    items=DataList(
                        items=(
                            Paragraph(parts=("First method.",)),
                            Paragraph(parts=("Second method.",)),
                        )
                    )
                ),
                Equation(expression=r"E = mc^2", label="eq:energy"),
                CodeBlock(source="result = solve()", language="python"),
                subsection,
            ),
        )

        assert isinstance(section, DataObjectModel)
        assert isinstance(section.content[4], DocumentSection)

        markdown: MarkdownSection = section.to_md()
        latex: TexSection = section.to_tex()

        assert markdown.render() == (
            "## Methods\n\n"
            "Introductory prose.\n\n"
            "- First method.\n- Second method.\n\n"
            "$$\nE = mc^2\n\\label{eq:energy}\n$$\n\n"
            "```python\nresult = solve()\n```\n\n"
            "### Nested\n\n"
            "Inline $k^2$ text.\n"
        )
        assert latex.render() == (
            "\\section{Methods}\n\n"
            "Introductory prose.\n\n"
            "\\begin{itemize}\n"
            "\\item First method.\n"
            "\\item Second method.\n"
            "\\end{itemize}\n\n"
            "\\begin{equation}\n"
            "E = mc^2\n"
            "\\label{eq:energy}\n"
            "\\end{equation}\n\n"
            "\\begin{verbatim}\n"
            "result = solve()\n"
            "\\end{verbatim}\n\n"
            "\\subsection{Nested}\n\n"
            "Inline $k^2$ text.\n"
        )

    def test__rendering__supports_numbered_table_and_diagram_components(
        self,
    ) -> None:
        """Render the added universal ordered-list, table, and diagram values.

        Exact Markdown and LaTeX strings are independent component-dispatch
        oracles. The Mermaid LaTeX representation intentionally preserves its
        semantic source and does not claim visual diagram rendering.
        """

        table: Table[str] = Table(
            columns=DataList(
                items=(TableColumn(name="Name"), TableColumn(name="Value"))
            ),
            rows=DataList(
                items=(
                    TableRow(
                        cells=DataList(
                            items=(
                                TableCell(value="alpha"),
                                TableCell(value="beta"),
                            )
                        )
                    ),
                )
            ),
        )
        section: DocumentSection = DocumentSection(
            title="Components",
            content=(
                NumberedList(
                    items=DataList(
                        items=(
                            Paragraph(parts=("First.",)),
                            Paragraph(parts=("Second.",)),
                        )
                    )
                ),
                table,
                MermaidDiagram(source="flowchart TD\n    A --> B"),
            ),
        )

        assert section.to_md().render() == (
            "## Components\n\n"
            "1. First.\n2. Second.\n\n"
            "| Name | Value |\n"
            "| --- | --- |\n"
            "| alpha | beta |\n\n"
            "```mermaid\nflowchart TD\n    A --> B\n```\n"
        )
        assert section.to_tex().render() == (
            "\\section{Components}\n\n"
            "\\begin{enumerate}\n"
            "\\item First.\n"
            "\\item Second.\n"
            "\\end{enumerate}\n\n"
            "\\begin{tabular}{ll}\n"
            "Name & Value \\\\\n"
            "\\hline\n"
            "alpha & beta \\\\\n"
            "\\end{tabular}\n\n"
            "\\begin{verbatim}\n"
            "flowchart TD\n"
            "    A --> B\n"
            "\\end{verbatim}\n"
        )
