<!-- Generated from specs/json/architecture/projectkoios/serialization/contracts/JsonSerializer/index.json. -->

# Class JsonSerializer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/contracts/JsonSerializer/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/contracts/JsonSerializer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/contracts/JsonSerializer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.contracts.json-serializer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `4f24dafb35d24fa007e331e72d5b13a65dc4d08da427a1e78c119fb54c059f49`

## Current contract

`JsonSerializer[RecordT, WireT]` is an abstract, stateless boundary for serializing one exact record type to JSON `str` or `bytes` without filesystem effects. Concrete serializers define supported values, canonical representation, and error policy.

## Evidence

- `TypedJsonMappingSerializer` is the concrete production implementation.
- Serialization and document-family tests exercise the concrete contract; no test independently instantiates this abstract class.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/serialization/contracts.py`
- `typescript/src/projectkoios/serialization/contracts.ts`
