<!-- Generated from specs/json/architecture/projectkoios/serialization/mapping_json/TypedJsonMappingDeserializer/index.json. -->

# Class TypedJsonMappingDeserializer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/mapping_json/TypedJsonMappingDeserializer/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/mapping_json/TypedJsonMappingDeserializer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/mapping_json/TypedJsonMappingDeserializer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.mapping-json.typed-json-mapping-deserializer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `fb68f353e843b29eac430569b2204ed68c16c39a6bc62e932fff8e21f7adebe2`

## Current contract

`TypedJsonMappingDeserializer` is a concrete `JsonDeserializer` from strict UTF-8 JSON bytes to a typed-value mapping. It delegates byte decoding and typed reconstruction to `TypedJsonValueCodec`, rejects a non-mapping root, and supplies no defaults for absent domain fields.

## Evidence

- `python/test/projectkoios/serialization/test__StrWireEnum.py` exercises record reconstruction through this action.
- `python/test/projectkoios/tasks/docs/test__TasksDocumentIndex.py` directly consumes the action for strict mapping fixtures.
- Policy and Tasks document-index tests exercise the action through `BaseTypedRecord.from_json()`.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/serialization/mapping_json.py`
- `src/typescript/projectkoios/serialization/mapping_json.ts`
