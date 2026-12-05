<!-- Generated from specs/json/architecture/projectkoios/docs/tables/index.json. -->

# Module projectkoios.docs.tables

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/tables/index.json`](../../../../../specs/json/architecture/projectkoios/docs/tables/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/tables/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.tables`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `7d43db79a824568324760fdba22e6505bd56010bb05fedcccd474ceb0399c4a5`

## Current responsibility

The module owns immutable generic table primitives: named columns, typed cells, ordered rows, and rectangular tables. These universal document components retain structure and shape and render deterministic Markdown and LaTeX.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `TableColumn` | One unique, nonempty, single-line column name. |
| `TableCell` | One typed cell value. |
| `TableRow` | Ordered `DataList` of typed cells with immutable sequence behavior. |
| `Table` | Nonzero unique columns, ordered rows, and rectangular row widths. |

## Navigation

- [`TableColumn`](TableColumn/index.md)
- [`TableCell`](TableCell/index.md)
- [`TableRow`](TableRow/index.md)
- [`Table`](Table/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/docs/tables.py`
