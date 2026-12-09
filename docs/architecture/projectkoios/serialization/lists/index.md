<!-- Generated from specs/json/architecture/projectkoios/serialization/lists/index.json. -->

# Module projectkoios.serialization.lists

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/lists/index.json`](../../../../../specs/json/architecture/projectkoios/serialization/lists/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/lists/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.lists`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `76036e3b5759de23b1cb3c5b2a30402683a98eef061b0084f96849e48d8c96f6`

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

- `python/src/projectkoios/serialization/lists.py`
- `typescript/src/projectkoios/serialization/lists.ts`
