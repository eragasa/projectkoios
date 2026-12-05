<!-- Generated from specs/json/architecture/projectkoios/serialization/mapping_json/TypedJsonMappingSerializer/index.json. -->

# Class TypedJsonMappingSerializer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/mapping_json/TypedJsonMappingSerializer/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/mapping_json/TypedJsonMappingSerializer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/mapping_json/TypedJsonMappingSerializer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.mapping-json.typed-json-mapping-serializer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `96317206d1289cdd8e0a83496f3b02fbd13a422cbfd6e7c3f4eb66ba7a4fbb47`

## Current contract

`TypedJsonMappingSerializer` is a concrete `JsonSerializer` for string-keyed typed-value mappings. Construction creates one closed `TypedJsonValueCodec`; serialization requires a mapping root and delegates normalization and canonical byte production without filesystem effects or domain schema.

## Evidence

- `tests/projectkoios/serialization/test__StrWireEnum.py` exercises canonical record serialization through this action.
- Policy and Tasks document-index tests exercise the action through `BaseTypedRecord.to_json()`.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/serialization/mapping_json.py`
- `src/typescript/projectkoios/serialization/mapping_json.ts`
