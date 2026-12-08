"""Contracts for inherited semantic Policy documents and rendering."""

from __future__ import annotations

import pytest
from projectkoios.docs.base.document import BaseDocument
from projectkoios.docs.code import CodeBlock
from projectkoios.docs.diagrams import MermaidDiagram
from projectkoios.docs.lists.bulleted import BulletedList
from projectkoios.docs.lists.numbered import NumberedList
from projectkoios.docs.paragraph import Paragraph
from projectkoios.docs.section import DocumentSection
from projectkoios.docs.tables import Table
from projectkoios.policy.docs.index import (
    PolicyDocumentIndex,
    PolicyDocumentSection,
)


class TestPolicyDocumentIndex:
    """Own Policy document inheritance and semantic reconstruction evidence."""

    def test__document__reconstructs_universal_components(
        self,
        policy_document: PolicyDocumentIndex,
    ) -> None:
        """Reconstruct every Policy block as its universal semantic type.

        Parameters
        ----------
        policy_document
            Representative reconstructed semantic Policy leaf.
        """

        document: PolicyDocumentIndex = policy_document
        section: PolicyDocumentSection = document.sections[0]

        assert isinstance(document, BaseDocument)
        assert isinstance(section, DocumentSection)
        assert isinstance(section.content[0], Paragraph)
        assert isinstance(section.content[1], BulletedList)
        assert isinstance(section.content[2], NumberedList)
        assert isinstance(section.content[3], Table)
        assert isinstance(section.content[4], CodeBlock)
        assert isinstance(section.content[5], MermaidDiagram)
        assert isinstance(section.content[6], PolicyDocumentSection)
        assert document.document_id == document.policy_id
        assert document.author is None
        assert document.bibliography is None

    def test__json__round_trips_exact_policy_mapping(
        self,
        policy_document: PolicyDocumentIndex,
    ) -> None:
        """Preserve the existing Policy wire mapping through typed JSON.

        Parameters
        ----------
        policy_document
            Representative reconstructed semantic Policy leaf.
        """

        document: PolicyDocumentIndex = policy_document
        expected = document.to_dict()
        reconstructed: PolicyDocumentIndex = PolicyDocumentIndex.from_json(
            document.to_json()
        )

        assert reconstructed == document
        assert reconstructed.to_dict() == expected

    def test__rendering__delegates_to_universal_components(
        self,
        policy_document: PolicyDocumentIndex,
    ) -> None:
        """Render recursive universal Policy components in both formats.

        Parameters
        ----------
        policy_document
            Representative reconstructed semantic Policy leaf.
        """

        document: PolicyDocumentIndex = policy_document

        markdown: str = document.to_md()
        latex: str = document.to_tex()

        assert markdown.startswith("# Example policy\n")
        assert "## Rules" in markdown
        assert "- First rule.\n- Second rule." in markdown
        assert "1. Prepare.\n2. Verify." in markdown
        assert "| State | Meaning |" in markdown
        assert '```python\nprint("ready")\n```' in markdown
        assert "```mermaid\nflowchart LR\n    A --> B\n```" in markdown
        assert "### Details" in markdown
        assert r"\section*{Example policy}" in latex
        assert r"\section{Rules}" in latex
        assert r"\begin{itemize}" in latex
        assert r"\begin{enumerate}" in latex
        assert r"\begin{tabular}" in latex

    @pytest.fixture
    def policy_document(self) -> PolicyDocumentIndex:
        """Provide one complete semantic Policy document.

        Returns
        -------
        PolicyDocumentIndex
            Representative leaf covering every supported block shape.
        """

        return PolicyDocumentIndex.from_dict(
            {
                "$schema": (
                    "https://projectkoios.com/specs/json/policy/schema/v0/"
                    "schema.json"
                ),
                "schema_version": 1,
                "policy_id": "projectkoios.example",
                "policy_version": "0.1.0",
                "status": "Draft",
                "title": "Example policy",
                "sections": [
                    {
                        "title": "Rules",
                        "blocks": [
                            {
                                "type": "paragraph",
                                "text": "Requirements follow.",
                            },
                            {
                                "type": "bullet_list",
                                "items": ["First rule.", "Second rule."],
                            },
                            {
                                "type": "numbered_list",
                                "items": ["Prepare.", "Verify."],
                            },
                            {
                                "type": "table",
                                "columns": ["State", "Meaning"],
                                "rows": [["READY", "Work may proceed."]],
                            },
                            {
                                "type": "code",
                                "language": "python",
                                "source": 'print("ready")',
                            },
                            {
                                "type": "diagram",
                                "notation": "mermaid",
                                "source": "flowchart LR\n    A --> B",
                            },
                        ],
                        "sections": [
                            {
                                "title": "Details",
                                "blocks": [
                                    {
                                        "type": "paragraph",
                                        "text": "Nested guidance.",
                                    }
                                ],
                                "sections": [],
                            }
                        ],
                    }
                ],
            }
        )
