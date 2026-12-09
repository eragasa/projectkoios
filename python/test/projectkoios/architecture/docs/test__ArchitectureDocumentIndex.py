"""Class-owned contracts for semantic ``ArchitectureDocumentIndex`` values.

These routine software-verification tests establish universal document
inheritance, exact mapping reconstruction, specialized section components, and
Markdown/LaTeX availability. They do not accept an architecture design.
"""

from __future__ import annotations

import pytest
from projectkoios.architecture.docs.index import (
    ArchitectureDocumentIndex,
    ArchitectureDocumentSection,
)
from projectkoios.docs.base.document import BaseDocument
from projectkoios.docs.code import CodeBlock
from projectkoios.docs.diagrams import MermaidDiagram
from projectkoios.docs.lists.bulleted import BulletedList
from projectkoios.docs.lists.numbered import NumberedList
from projectkoios.docs.paragraph import Paragraph
from projectkoios.docs.tables import Table


class TestArchitectureDocumentIndex:
    """Own inheritance, reconstruction, and semantic output evidence."""

    def test__document__specializes_universal_document_components(
        self,
        architecture_document: ArchitectureDocumentIndex,
    ) -> None:
        """Reconstruct every Architecture block as a universal component.

        Parameters
        ----------
        architecture_document
            Representative reconstructed semantic Architecture document.

        Notes
        -----
        Concrete component types and exact semantic identity are the
        independent reconstruction oracle. Passing does not establish that the
        represented architecture is accepted or complete.
        """

        document: ArchitectureDocumentIndex = architecture_document
        section: ArchitectureDocumentSection = document.sections[0]

        assert isinstance(document, BaseDocument)
        assert document.document_id == "projectkoios.example"
        assert document.author is None
        assert document.bibliography is None
        assert isinstance(section, ArchitectureDocumentSection)
        assert isinstance(section.content[0], Paragraph)
        assert isinstance(section.content[1], BulletedList)
        assert isinstance(section.content[2], NumberedList)
        assert isinstance(section.content[3], Table)
        assert isinstance(section.content[4], CodeBlock)
        assert isinstance(section.content[5], MermaidDiagram)
        assert isinstance(section.content[6], ArchitectureDocumentSection)

    def test__from_json__round_trips_exact_architecture_mapping(
        self,
        architecture_document: ArchitectureDocumentIndex,
    ) -> None:
        """Round-trip every source field through the shared typed-record path.

        Parameters
        ----------
        architecture_document
            Representative reconstructed semantic Architecture document.

        Notes
        -----
        Equality of the reconstructed immutable document and exact mappings is
        the independent oracle. Passing does not equate reserialized bytes with
        authoritative source-byte evidence retained by validators.
        """

        document: ArchitectureDocumentIndex = architecture_document
        reconstructed: ArchitectureDocumentIndex = (
            ArchitectureDocumentIndex.from_json(document.to_json())
        )

        assert reconstructed == document
        assert reconstructed.to_dict() == document.to_dict()

    def test__rendering__provides_markdown_and_tex_semantics(
        self,
        architecture_document: ArchitectureDocumentIndex,
    ) -> None:
        """Render specialized sections through both universal text outputs.

        Parameters
        ----------
        architecture_document
            Representative reconstructed semantic Architecture document.

        Notes
        -----
        Representative headings, list markers, table syntax, and Mermaid source
        are independent output oracles. Passing does not claim visual Mermaid
        rendering in LaTeX or generated-file provenance.
        """

        document: ArchitectureDocumentIndex = architecture_document
        markdown: str = document.to_md()
        latex: str = document.to_tex()

        assert markdown.startswith("# Example architecture\n\n## Components")
        assert "- First bullet." in markdown
        assert "1. First step." in markdown
        assert "| Name | Meaning |" in markdown
        assert "```mermaid" in markdown
        assert latex.startswith("\\section*{Example architecture}")
        assert "\\begin{itemize}" in latex
        assert "\\begin{enumerate}" in latex
        assert "\\begin{tabular}{ll}" in latex
        assert "\\begin{verbatim}" in latex

    @pytest.fixture
    def architecture_document(self) -> ArchitectureDocumentIndex:
        """Provide one complete semantic Architecture document.

        Returns
        -------
        ArchitectureDocumentIndex
            Reconstructed representative semantic document.
        """

        return ArchitectureDocumentIndex.from_dict(
            {
                "$schema": (
                    "https://projectkoios.com/specs/json/architecture/"
                    "schema/v0/schema.json"
                ),
                "schema_version": 1,
                "architecture_id": "projectkoios.example",
                "architecture_version": "0.1.0",
                "status": "Draft",
                "title": "Example architecture",
                "sections": [
                    {
                        "title": "Components",
                        "blocks": [
                            {"type": "paragraph", "text": "Overview."},
                            {
                                "type": "bullet_list",
                                "items": ["First bullet."],
                            },
                            {
                                "type": "numbered_list",
                                "items": ["First step."],
                            },
                            {
                                "type": "table",
                                "columns": ["Name", "Meaning"],
                                "rows": [["A", "Component A"]],
                            },
                            {
                                "type": "code",
                                "language": "python",
                                "source": "value = 1",
                            },
                            {
                                "type": "diagram",
                                "notation": "mermaid",
                                "source": "flowchart TD\n    A --> B",
                            },
                        ],
                        "sections": [
                            {
                                "title": "Nested",
                                "blocks": [
                                    {
                                        "type": "paragraph",
                                        "text": "Nested details.",
                                    }
                                ],
                                "sections": [],
                            }
                        ],
                    }
                ],
            }
        )
