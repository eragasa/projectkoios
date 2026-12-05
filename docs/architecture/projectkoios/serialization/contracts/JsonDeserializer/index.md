<!-- Generated from specs/json/architecture/projectkoios/serialization/contracts/JsonDeserializer/index.json. -->

# Class JsonDeserializer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/contracts/JsonDeserializer/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/contracts/JsonDeserializer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/contracts/JsonDeserializer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.contracts.json-deserializer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `669eb735ee3172b9bf8d539b68c53ccf19ac6022c122c8949db2c78a0896bab1`

## Current contract

`JsonDeserializer[RecordT, WireT]` is an abstract, stateless boundary for reconstructing one exact record type from JSON `str` or `bytes` without filesystem effects. Concrete deserializers own accepted wire details and reconstruction failures.

## Evidence

- `TypedJsonMappingDeserializer` is the concrete production implementation.
- Serialization and document-family tests exercise the concrete contract; no test independently instantiates this abstract class.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/serialization/contracts.py`
