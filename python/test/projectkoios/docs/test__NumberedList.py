"""Class-owned contracts for semantic ``NumberedList`` values.

These routine software-verification tests establish ordered paragraph rendering
and construction invariants. They do not infer execution or dependency order.
"""

from __future__ import annotations

from typing import cast

import pytest
from projectkoios.base import DataObjectModel
from projectkoios.docs.lists.base import DocumentList
from projectkoios.docs.lists.numbered import NumberedList
from projectkoios.docs.paragraph import Paragraph
from projectkoios.serialization.lists import DataList


class TestNumberedList:
    """Own ordered Markdown/LaTeX and validation evidence."""

    def test__rendering__preserves_item_order(self) -> None:
        """Render semantic paragraphs with ordered target-format markers.

        Exact strings are the independent order and rendering oracle. Passing
        establishes presentation order only and does not assign workflow or
        dependency meaning to the represented items.
        """

        values: NumberedList = NumberedList(
            items=DataList(
                items=(
                    Paragraph(parts=("First.",)),
                    Paragraph(parts=("Second.",)),
                )
            )
        )

        assert isinstance(values, DataObjectModel)
        assert isinstance(values, DocumentList)
        assert values.to_md() == "1. First.\n2. Second.\n"
        assert values.to_tex() == (
            "\\begin{enumerate}\n"
            "\\item First.\n"
            "\\item Second.\n"
            "\\end{enumerate}\n"
        )

    def test__construction__requires_nonempty_paragraphs(self) -> None:
        """Reject empty inventories and values of another semantic type.

        Empty and wrong-type values are independent negative oracles. Passing
        does not assess the prose quality of accepted paragraphs.
        """

        with pytest.raises(ValueError, match="must not be empty"):
            NumberedList(items=DataList(items=()))

        with pytest.raises(TypeError, match="only Paragraph"):
            NumberedList(
                items=DataList(
                    items=(cast(Paragraph, object()),)
                )
            )
