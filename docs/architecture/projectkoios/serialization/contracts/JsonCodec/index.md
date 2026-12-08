<!-- Generated from specs/json/architecture/projectkoios/serialization/contracts/JsonCodec/index.json. -->

# Class JsonCodec

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/contracts/JsonCodec/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/contracts/JsonCodec/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/contracts/JsonCodec/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.contracts.json-codec`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `9fb08adfef415a0d1f2c81252972a9cbfc16b1e8dc30b7307277119909d61198`

## Current contract

`JsonCodec[RecordT, WireT]` combines matching `JsonSerializer` and `JsonDeserializer` abstract contracts. It adds no state, methods, representation policy, or side effects.

## Evidence boundary

The class exists as a nominal combined boundary and has no concrete implementation or focused test in this repository. Concrete mapping actions currently consume the serializer and deserializer contracts separately.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/serialization/contracts.py`
- `src/typescript/projectkoios/serialization/contracts.ts`
