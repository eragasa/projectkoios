<!-- Generated from specs/json/architecture/projectkoios/docs/tables/TableRow/index.json. -->

# Class TableRow

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/tables/TableRow/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/tables/TableRow/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/tables/TableRow/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.tables.table-row`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `ff2c0408b9f4260a4cb9efb0507518944f9011e4b0ab8b25b5a56417d4e66cd3`

## Current contract

`TableRow[ValueT]` is a frozen, slotted `DataObjectModel` and immutable `Sequence` of `TableCell[ValueT]` values. Its `cells` field must be a `DataList` containing only table cells.

A row may exist independently with any width. Its containing `Table` requires the width to equal the table column count.

## Evidence

- `python/test/projectkoios/docs/test__Table.py` covers ordered cell access, typed values, collection-type checks, and width validation by the containing table.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/tables.py`
