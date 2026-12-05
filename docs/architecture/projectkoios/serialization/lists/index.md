<!-- Generated from specs/json/architecture/projectkoios/serialization/lists/index.json. -->

# Module projectkoios.serialization.lists

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/lists/index.json`](../../../../../specs/json/architecture/projectkoios/serialization/lists/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/lists/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.lists`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `238681658390a9a8eac11b39847417da429280dd5aad19aecac76ef2e2b855e0`

## Current responsibility

The module owns the immutable ordered-list primitive shared by structured records and documents. It preserves exact item order and requires an exact built-in tuple at construction.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `DataList` | Immutable generic `Sequence` backed by an exact tuple of items. |

## Navigation

- [`DataList`](DataList/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/serialization/lists.py`
