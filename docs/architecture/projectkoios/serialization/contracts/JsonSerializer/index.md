<!-- Generated from specs/json/architecture/projectkoios/serialization/contracts/JsonSerializer/index.json. -->

# Class JsonSerializer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/contracts/JsonSerializer/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/contracts/JsonSerializer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/contracts/JsonSerializer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.contracts.json-serializer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `949a41267bab6dab9b8a8f508dcd66fed6b149b87dd9fc3c60f257e6b05b23fd`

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
- `src/typescript/projectkoios/serialization/contracts.ts`
