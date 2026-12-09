"""Immutable rectangular table primitives."""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from typing import overload

from projectkoios.base import DataObjectModel
from projectkoios.docs._compatibility import deprecated_document_surface
from projectkoios.serialization.lists import DataList


@deprecated_document_surface(
    replacement="projectkoios.docs.semantic.documents.tables.table.Table"
)
@dataclass(frozen=True, slots=True)
class TableColumn(DataObjectModel):
    """Represent one named table column."""

    name: str

    def __post_init__(self) -> None:
        if type(self.name) is not str or not self.name:
            raise ValueError("table column name must be a nonempty string")
        if "\n" in self.name or "\r" in self.name:
            raise ValueError("table column name must be a single line")


@deprecated_document_surface(
    replacement="projectkoios.docs.semantic.documents.tables.table.Table"
)
@dataclass(frozen=True, slots=True)
class TableCell[ValueT](DataObjectModel):
    """Represent one typed table cell value."""

    value: ValueT


@deprecated_document_surface(
    replacement="projectkoios.docs.semantic.documents.tables.table.Table"
)
@dataclass(frozen=True, slots=True)
class TableRow[ValueT](DataObjectModel, Sequence[TableCell[ValueT]]):
    """Represent one ordered row of typed table cells."""

    cells: DataList[TableCell[ValueT]]

    def __post_init__(self) -> None:
        if not isinstance(self.cells, DataList):
            raise TypeError("table row cells must be DataList")
        if not all(isinstance(cell, TableCell) for cell in self.cells):
            raise TypeError(
                "table row cells must contain only TableCell values"
            )

    def __len__(self) -> int:
        return len(self.cells)

    def __iter__(self) -> Iterator[TableCell[ValueT]]:
        return iter(self.cells)

    @overload
    def __getitem__(self, index: int) -> TableCell[ValueT]: ...

    @overload
    def __getitem__(
        self,
        index: slice,
    ) -> tuple[TableCell[ValueT], ...]: ...

    def __getitem__(
        self,
        index: int | slice,
    ) -> TableCell[ValueT] | tuple[TableCell[ValueT], ...]:
        return self.cells[index]


@deprecated_document_surface(
    replacement="projectkoios.docs.semantic.documents.tables.table.Table"
)
@dataclass(frozen=True, slots=True)
class Table[ValueT](DataObjectModel, Sequence[TableRow[ValueT]]):
    """Represent one immutable rectangular table."""

    columns: DataList[TableColumn]
    rows: DataList[TableRow[ValueT]]

    def __post_init__(self) -> None:
        if not isinstance(self.columns, DataList):
            raise TypeError("table columns must be DataList")
        if not self.columns:
            raise ValueError("table must contain at least one column")
        if not all(isinstance(column, TableColumn) for column in self.columns):
            raise TypeError(
                "table columns must contain only TableColumn values"
            )
        names: tuple[str, ...] = tuple(column.name for column in self.columns)
        if len(set(names)) != len(names):
            raise ValueError("table column names must be unique")
        if not isinstance(self.rows, DataList):
            raise TypeError("table rows must be DataList")
        if not all(isinstance(row, TableRow) for row in self.rows):
            raise TypeError("table rows must contain only TableRow values")
        for row in self.rows:
            if len(row) != len(self.columns):
                raise ValueError(
                    "every table row must match the table column count"
                )

    def __len__(self) -> int:
        return len(self.rows)

    def __iter__(self) -> Iterator[TableRow[ValueT]]:
        return iter(self.rows)

    @overload
    def __getitem__(self, index: int) -> TableRow[ValueT]: ...

    @overload
    def __getitem__(
        self,
        index: slice,
    ) -> tuple[TableRow[ValueT], ...]: ...

    def __getitem__(
        self,
        index: int | slice,
    ) -> TableRow[ValueT] | tuple[TableRow[ValueT], ...]:
        return self.rows[index]

    def to_md(self) -> str:
        """Render a string-valued table as deterministic Markdown.

        Returns
        -------
        str
            Markdown table ending in exactly one newline.

        Raises
        ------
        TypeError
            A cell value is not a built-in string.
        """

        header: str = "| " + " | ".join(
            self._markdown_cell(value=column.name)
            for column in self.columns
        ) + " |"
        delimiter: str = "| " + " | ".join(
            "---" for _ in self.columns
        ) + " |"
        rows: list[str] = []
        for row in self.rows:
            rows.append(
                "| "
                + " | ".join(
                    self._markdown_cell(
                        value=self._string_cell(value=cell.value)
                    )
                    for cell in row
                )
                + " |"
            )
        return "\n".join((header, delimiter, *rows)) + "\n"

    def to_tex(self) -> str:
        """Render a string-valued table as deterministic LaTeX.

        Returns
        -------
        str
            LaTeX tabular environment ending in exactly one newline.

        Raises
        ------
        TypeError
            A cell value is not a built-in string.
        """

        alignment: str = "l" * len(self.columns)
        lines: list[str] = [f"\\begin{{tabular}}{{{alignment}}}"]
        lines.append(
            " & ".join(
                self._tex_cell(value=column.name)
                for column in self.columns
            )
            + r" \\"
        )
        lines.append(r"\hline")
        for row in self.rows:
            lines.append(
                " & ".join(
                    self._tex_cell(
                        value=self._string_cell(value=cell.value)
                    )
                    for cell in row
                )
                + r" \\"
            )
        lines.append(r"\end{tabular}")
        return "\n".join(lines) + "\n"

    @staticmethod
    def _string_cell(*, value: object) -> str:
        if type(value) is not str:
            raise TypeError("rendered table cells must be built-in strings")
        return value

    @staticmethod
    def _markdown_cell(*, value: str) -> str:
        return value.replace("|", r"\|").replace("\n", "<br>")

    @staticmethod
    def _tex_cell(*, value: str) -> str:
        replacements: dict[str, str] = {
            "\\": r"\textbackslash{}",
            "&": r"\&",
            "%": r"\%",
            "$": r"\$",
            "#": r"\#",
            "_": r"\_",
            "{": r"\{",
            "}": r"\}",
            "~": r"\textasciitilde{}",
            "^": r"\textasciicircum{}",
            "\n": r"\newline ",
        }
        return "".join(
            replacements.get(character, character) for character in value
        )
