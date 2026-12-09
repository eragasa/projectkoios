"""Class-owned contracts for semantic ``BulletedList`` values.

These routine software-verification tests establish non-ordinal paragraph
rendering and construction invariants. They do not infer rank, dependency,
priority, or execution order.
"""

from __future__ import annotations

from typing import cast

import pytest
from projectkoios.base import DataObjectModel
from projectkoios.docs.citation_style import CitationStyle
from projectkoios.docs.lists.base import DocumentList
from projectkoios.docs.lists.bulleted import BulletedList
from projectkoios.docs.paragraph import Paragraph
from projectkoios.serialization.lists import DataList


class TestBulletedList:
    """Own bulleted Markdown/LaTeX and validation evidence."""

    def test__rendering__preserves_nonordinal_item_order(self) -> None:
        """Render grouped paragraphs with deterministic target markers.

        Exact strings are the independent rendering oracle. Stable source order
        does not assign ordinal, workflow, dependency, or priority meaning.
        """

        values = BulletedList(
            items=DataList(
                items=(
                    Paragraph(parts=("First line\ncontinued",)),
                    Paragraph(parts=("Second item.",)),
                )
            )
        )

        assert isinstance(values, DataObjectModel)
        assert isinstance(values, DocumentList)
        assert values.to_md() == (
            "- First line\n" "  continued\n" "- Second item.\n"
        )
        assert values.to_tex() == (
            "\\begin{itemize}\n"
            "\\item First line\n"
            "continued\n"
            "\\item Second item.\n"
            "\\end{itemize}\n"
        )

    def test__rendering__rejects_invalid_citation_style(self) -> None:
        """Reject a citation-style value outside the semantic enum."""

        values = BulletedList(
            items=DataList(items=(Paragraph(parts=("Item.",)),))
        )

        with pytest.raises(TypeError, match="CitationStyle"):
            values.to_md(citation_style=cast(CitationStyle, object()))

    def test__construction__requires_nonempty_paragraphs(self) -> None:
        """Reject empty inventories and values of another semantic type."""

        with pytest.raises(TypeError, match="DataList"):
            BulletedList(items=cast(DataList[Paragraph], []))

        with pytest.raises(ValueError, match="must not be empty"):
            BulletedList(items=DataList(items=()))

        with pytest.raises(TypeError, match="only Paragraph"):
            BulletedList(
                items=DataList(items=(cast(Paragraph, object()),))
            )
