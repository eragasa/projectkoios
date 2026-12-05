<!-- Generated from specs/json/architecture/projectkoios/serialization/contracts/JsonSerializer/index.json. -->

# Class JsonSerializer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/contracts/JsonSerializer/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/contracts/JsonSerializer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/contracts/JsonSerializer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.contracts.json-serializer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `dafab3b2880542a371e11e2df68cc5d2bd8e50c9c13093e968a1efa1d38aff00`

## Current contract

`JsonSerializer[RecordT, WireT]` is an abstract, stateless boundary for serializing one exact record type to JSON `str` or `bytes` without filesystem effects. Concrete serializers define supported values, canonical representation, and error policy.

## Evidence

- `TypedJsonMappingSerializer` is the concrete production implementation.
- Serialization and document-family tests exercise the concrete contract; no test independently instantiates this abstract class.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/serialization/contracts.py`
