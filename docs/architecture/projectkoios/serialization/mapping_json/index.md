<!-- Generated from specs/json/architecture/projectkoios/serialization/mapping_json/index.json. -->

# Module projectkoios.serialization.mapping_json

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/mapping_json/index.json`](../../../../../specs/json/architecture/projectkoios/serialization/mapping_json/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/mapping_json/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.mapping-json`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `a5c1d48aad428100044fe4a9a0a3987b4ea89a801de4b7231967ad75fb422a48`

## Current responsibility

The module adapts the generic typed-value codec to string-keyed mapping roots. It validates the root boundary, delegates canonical JSON behavior, restores tuples and nested values, and supplies no domain fields or defaults.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `TypedJsonMappingSerializer` | Serialize a supported mapping root to canonical UTF-8 JSON bytes. |
| `TypedJsonMappingDeserializer` | Decode strict JSON bytes and require a reconstructed mapping root. |

## Navigation

- [`TypedJsonMappingSerializer`](TypedJsonMappingSerializer/index.md)
- [`TypedJsonMappingDeserializer`](TypedJsonMappingDeserializer/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/serialization/mapping_json.py`
- `src/typescript/projectkoios/serialization/mapping_json.ts`
