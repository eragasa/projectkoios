<!-- Generated from specs/json/architecture/projectkoios/serialization/lists/index.json. -->

# Module projectkoios.serialization.lists

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/lists/index.json`](../../../../../specs/json/architecture/projectkoios/serialization/lists/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/lists/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.lists`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `a362739b356e4810a7535d79539aad48f40293b823555c0b50c6f5cd6d4fd3b9`

## Current responsibility

The module owns the immutable ordered-list primitive shared by structured records and documents. It preserves exact item order. Python requires an exact built-in tuple; TypeScript copies the supplied array into a frozen readonly array because JavaScript has no tuple runtime type.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `DataList` | Immutable generic `Sequence` backed by an exact tuple of items. |

## Navigation

- [`DataList`](DataList/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/serialization/lists.py`
- `src/typescript/projectkoios/serialization/lists.ts`
