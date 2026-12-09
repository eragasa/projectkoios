"""Class-owned contracts for universal semantic ``Table`` values.

These routine software-verification tests establish immutable rectangular shape
and deterministic Markdown and LaTeX rendering. They do not assign meaning to
cell contents.
"""

from __future__ import annotations

import pytest
from projectkoios.base import DataObjectModel
from projectkoios.docs.tables import (
    Table,
    TableCell,
    TableColumn,
    TableRow,
)
from projectkoios.serialization.lists import DataList


class TestTable:
    """Own structural and target-format table evidence."""

    def test__sequence__preserves_columns_rows_and_typed_cells(self) -> None:
        """Retain immutable column, row, and string-cell order.

        Exact sequence values are the independent structural oracle. Passing
        does not establish presentation or domain meaning beyond retained
        ordering and rectangular shape.
        """

        table: Table[str] = self._table()

        assert isinstance(table, DataObjectModel)
        assert [column.name for column in table.columns] == [
            "State",
            "Meaning",
        ]
        assert [cell.value for cell in table[0]] == [
            "READY",
            "Prerequisites are satisfied.",
        ]
        assert len(table) == 2

    def test__rendering__escapes_markdown_and_tex_cells(self) -> None:
        """Render document-table cells without target-syntax ambiguity.

        Exact strings are the independent escaping oracle. Passing does not
        establish support for arbitrary non-string cell types.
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
                                TableCell(value="a|b"),
                                TableCell(value="x_y"),
                            )
                        )
                    ),
                )
            ),
        )

        assert table.to_md() == (
            "| Name | Value |\n"
            "| --- | --- |\n"
            "| a\\|b | x_y |\n"
        )
        assert table.to_tex() == (
            "\\begin{tabular}{ll}\n"
            "Name & Value \\\\\n"
            "\\hline\n"
            "a|b & x\\_y \\\\\n"
            "\\end{tabular}\n"
        )

    def test__construction__requires_unique_rectangular_columns(self) -> None:
        """Reject duplicate columns and rows with the wrong width.

        Duplicate names and a one-cell row beneath two columns are independent
        negative oracles. Passing does not constrain accepted cell semantics.
        """

        with pytest.raises(ValueError, match="unique"):
            Table[str](
                columns=DataList(
                    items=(
                        TableColumn(name="Value"),
                        TableColumn(name="Value"),
                    )
                ),
                rows=DataList(items=()),
            )

        with pytest.raises(ValueError, match="column count"):
            Table[str](
                columns=DataList(
                    items=(
                        TableColumn(name="Name"),
                        TableColumn(name="Value"),
                    )
                ),
                rows=DataList(
                    items=(
                        TableRow(
                            cells=DataList(
                                items=(TableCell(value="only one"),)
                            )
                        ),
                    )
                ),
            )

    def test__construction__requires_nonempty_single_line_columns(
        self,
    ) -> None:
        """Reject missing columns and multiline column identities.

        Empty and multiline column inventories are independent negative
        oracles. Passing does not require any table rows.
        """

        with pytest.raises(ValueError, match="at least one column"):
            Table[str](
                columns=DataList(items=()),
                rows=DataList(items=()),
            )

        with pytest.raises(ValueError, match="single line"):
            TableColumn(name="bad\ncolumn")

    def _table(self) -> Table[str]:
        """Return one representative rectangular table for owned tests.

        Returns
        -------
        Table[str]
            Two-column, two-row immutable table.
        """

        return Table(
            columns=DataList(
                items=(TableColumn(name="State"), TableColumn(name="Meaning"))
            ),
            rows=DataList(
                items=(
                    TableRow(
                        cells=DataList(
                            items=(
                                TableCell(value="READY"),
                                TableCell(
                                    value="Prerequisites are satisfied."
                                ),
                            )
                        )
                    ),
                    TableRow(
                        cells=DataList(
                            items=(
                                TableCell(value="BLOCKED"),
                                TableCell(
                                    value="No safe next step exists."
                                ),
                            )
                        )
                    ),
                )
            ),
        )
