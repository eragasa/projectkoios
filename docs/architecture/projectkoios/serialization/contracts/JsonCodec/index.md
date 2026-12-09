<!-- Generated from specs/json/architecture/projectkoios/serialization/contracts/JsonCodec/index.json. -->

# Class JsonCodec

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/contracts/JsonCodec/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/contracts/JsonCodec/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/contracts/JsonCodec/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.contracts.json-codec`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `3273dba2621341466ffce4dd1a500c63ed0e477bb6a09a4b36a26bfd46a52068`

## Current contract

`JsonCodec[RecordT, WireT]` combines matching `JsonSerializer` and `JsonDeserializer` abstract contracts. It adds no state, methods, representation policy, or side effects.

## Evidence boundary

The class exists as a nominal combined boundary and has no concrete implementation or focused test in this repository. Concrete mapping actions currently consume the serializer and deserializer contracts separately.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/serialization/contracts.py`
- `typescript/src/projectkoios/serialization/contracts.ts`
