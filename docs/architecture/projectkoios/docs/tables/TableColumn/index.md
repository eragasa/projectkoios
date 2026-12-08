<!-- Generated from specs/json/architecture/projectkoios/docs/tables/TableColumn/index.json. -->

# Class TableColumn

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/tables/TableColumn/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/tables/TableColumn/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/tables/TableColumn/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.tables.table-column`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `323d8a2baf09aa06215eae0a00a82396ba054c9f8beecf486ba05f5a78f2624f`

## Current contract

`TableColumn` is a frozen, slotted `DataObjectModel` containing one nonempty, single-line built-in string name. A containing `Table` requires all column names to be unique.

## Evidence

- `python/test/projectkoios/docs/test__Table.py` covers valid column order, duplicate names, empty tables, and multiline-name rejection.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/tables.py`
