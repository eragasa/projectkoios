<!-- Generated from specs/json/architecture/projectkoios/docs/tables/TableRow/index.json. -->

# Class TableRow

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/tables/TableRow/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/tables/TableRow/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/tables/TableRow/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.tables.table-row`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `5cc42f6ade60f660be7baa7fc971d38526f5b2696643cdf94024fd2eff6a983f`

## Current contract

`TableRow[ValueT]` is a frozen, slotted `DataObjectModel` and immutable `Sequence` of `TableCell[ValueT]` values. Its `cells` field must be a `DataList` containing only table cells.

A row may exist independently with any width. Its containing `Table` requires the width to equal the table column count.

## Evidence

- `tests/projectkoios/docs/test__Table.py` covers ordered cell access, typed values, collection-type checks, and width validation by the containing table.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/tables.py`
