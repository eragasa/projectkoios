"""Semantic string-valued table records."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from ..record import SemanticRecord


@dataclass(frozen=True, slots=True, kw_only=True)
class TableRow(SemanticRecord):
    """Represent one ordered row of semantic table text.

    Attributes
    ----------
    type
        Stable ``table_row`` wire discriminator.
    cells
        Ordered text cells corresponding to an owning table's columns.
    """

    JSON_TYPE: ClassVar[str] = "table_row"

    type: Literal["table_row"] = "table_row"

    cells: tuple[str, ...] = field(
        metadata={
            "json_schema": {"maxItems": 256},
            "json_schema_items": {"maxLength": 65_536},
        }
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable table-row discriminator.

        Returns
        -------
        str
            Exact ``table_row`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate cell cardinality and bounded cell text.

        Raises
        ------
        ValueError
            If a cell is empty, too long, or the row exceeds 256 cells.
        """

        super().__post_init__()
        self._validate_tuple(value=self.cells, name="cells", maximum=256)
        for cell in self.cells:
            self._validate_text(value=cell, name="cell", maximum=65_536)


@dataclass(frozen=True, slots=True, kw_only=True)
class Table(SemanticRecord):
    """Represent one immutable rectangular semantic text table.

    Attributes
    ----------
    type
        Stable ``table`` wire discriminator.
    columns
        Nonempty ordered tuple of unique single-line column names.
    rows
        Ordered rows whose cell counts exactly match ``columns``.
    """

    JSON_TYPE: ClassVar[str] = "table"

    type: Literal["table"] = "table"

    columns: tuple[str, ...] = field(
        metadata={
            "json_schema": {"minItems": 1, "maxItems": 256},
            "json_schema_items": {"maxLength": 4096},
        }
    )
    rows: tuple[TableRow, ...] = field(
        default=(),
        metadata={"json_schema": {"maxItems": 100_000}},
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable table discriminator.

        Returns
        -------
        str
            Exact ``table`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate columns, row types, and rectangular shape.

        Raises
        ------
        TypeError
            If a row is not an exact :class:`TableRow`.
        ValueError
            If columns are empty, duplicated, multiline, or out of bounds, or
            if a row width differs from the column count.
        """

        super().__post_init__()
        self._validate_tuple(
            self.columns,
            name="columns",
            maximum=256,
            allow_empty=False,
        )
        for column in self.columns:
            self._validate_text(
                value=column,
                name="column",
                maximum=4096,
            )
            if "\n" in column or "\r" in column:
                raise ValueError("columns must be single-line text")
        if len(set(self.columns)) != len(self.columns):
            raise ValueError("columns must be unique")
        self._validate_tuple(
            value=self.rows,
            name="rows",
            maximum=100_000,
        )
        if any(type(row) is not TableRow for row in self.rows):
            raise TypeError("rows must contain TableRow values")
        # Rectangularity is a correlated invariant and cannot be expressed by
        # independent item schemas alone.
        if any(len(row.cells) != len(self.columns) for row in self.rows):
            raise ValueError("every row must match the column count")
