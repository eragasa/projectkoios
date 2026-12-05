<!-- Generated from specs/json/architecture/projectkoios/docs/tables/TableColumn/index.json. -->

# Class TableColumn

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/tables/TableColumn/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/tables/TableColumn/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/tables/TableColumn/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.tables.table-column`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `bb038b4b2abfecba7ce3370f56ab481def5fcbf403c7ac68ad94376d7fee2afe`

## Current contract

`TableColumn` is a frozen, slotted `DataObjectModel` containing one nonempty, single-line built-in string name. A containing `Table` requires all column names to be unique.

## Evidence

- `tests/projectkoios/docs/test__Table.py` covers valid column order, duplicate names, empty tables, and multiline-name rejection.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/tables.py`
