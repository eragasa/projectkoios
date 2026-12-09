<!-- Generated from specs/json/architecture/projectkoios/docs/tables/index.json. -->

# Module projectkoios.docs.tables

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/tables/index.json`](../../../../../specs/json/architecture/projectkoios/docs/tables/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/tables/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.tables`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `edc693b1f3b45f37fd7ca692bb0857a09fac0bcf0f99362eb6a31edb6610208f`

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

- `python/src/projectkoios/docs/tables.py`
