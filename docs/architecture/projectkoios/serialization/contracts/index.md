<!-- Generated from specs/json/architecture/projectkoios/serialization/contracts/index.json. -->

# Module projectkoios.serialization.contracts

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/contracts/index.json`](../../../../../specs/json/architecture/projectkoios/serialization/contracts/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/contracts/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.contracts`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `bbfc55803470f1836b8323bbc902dbb4d48a219784c06759bc9aeef8da234f1c`

## Current responsibility

The module defines effect-free abstract JSON serialization, deserialization, and combined codec boundaries parameterized by exact record and `str` or `bytes` wire types. Concrete implementations own supported records, representation details, and error policy.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `JsonSerializer` | Serialize one exact record type without filesystem effects. |
| `JsonDeserializer` | Reconstruct one exact record type from one JSON wire type. |
| `JsonCodec` | Combine matching serializer and deserializer contracts without state or behavior. |

## Evidence boundary

The abstract contracts have no focused direct test. `TypedJsonMappingSerializer` and `TypedJsonMappingDeserializer` provide concrete production implementations and are exercised through serialization, Policy, and Tasks tests.

## Navigation

- [`JsonSerializer`](JsonSerializer/index.md)
- [`JsonDeserializer`](JsonDeserializer/index.md)
- [`JsonCodec`](JsonCodec/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/serialization/contracts.py`
