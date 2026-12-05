<!-- Generated from specs/json/architecture/projectkoios/docs/tables/Table/index.json. -->

# Class Table

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/tables/Table/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/tables/Table/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/tables/Table/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.tables.table`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `354111a5e7900c4221d271a3d645e5a684eb852f77a8818dd3e1804ec63ccfcb`

## Current contract

`Table[ValueT]` is a frozen, slotted `DataObjectModel` and immutable `Sequence` of `TableRow[ValueT]` values. It contains a nonempty `DataList` of uniquely named columns and a `DataList` of rows. Every row width equals the column count; an empty row collection is valid.

The table stores no presentation markers. It renders string-valued cells as deterministic Markdown and LaTeX with target-specific escaping.

## Evidence

- `tests/projectkoios/docs/test__Table.py` covers column and row order, typed cells, unique and nonempty columns, rectangular width, indexing, sequence length, and Markdown and LaTeX rendering.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/tables.py`
