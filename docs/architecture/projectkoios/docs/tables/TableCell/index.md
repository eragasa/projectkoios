<!-- Generated from specs/json/architecture/projectkoios/docs/tables/TableCell/index.json. -->

# Class TableCell

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/tables/TableCell/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/tables/TableCell/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/tables/TableCell/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.tables.table-cell`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `a661c1b62da8f3b2f4f9e89c7f788554ddb949ae9db06c8ad4eb6ed75e6f4252`

## Current contract

`TableCell[ValueT]` is a frozen, slotted `DataObjectModel` containing one typed value. The table primitive does not constrain the value type; the consuming domain selects and validates its cell inventory.

## Evidence

- `tests/projectkoios/docs/test__Table.py` covers string-valued cells and preservation through rows and tables.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/tables.py`
