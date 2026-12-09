<!-- Generated from specs/json/architecture/projectkoios/docs/tables/TableCell/index.json. -->

# Class TableCell

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/tables/TableCell/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/tables/TableCell/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/tables/TableCell/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.tables.table-cell`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `1a699190ee9c33cb9751c712c6c6f06c89d84b387f42a573a77d302da9e1ee14`

## Current contract

`TableCell[ValueT]` is a frozen, slotted `DataObjectModel` containing one typed value. The table primitive does not constrain the value type; the consuming domain selects and validates its cell inventory.

## Evidence

- `python/test/projectkoios/docs/test__Table.py` covers string-valued cells and preservation through rows and tables.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/tables.py`
