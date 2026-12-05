<!-- Generated from specs/json/architecture/projectkoios/serialization/typed_values/TypedJsonValueCodec/index.json. -->

# Class TypedJsonValueCodec

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/typed_values/TypedJsonValueCodec/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/typed_values/TypedJsonValueCodec/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/typed_values/TypedJsonValueCodec/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.typed-values.typed-json-value-codec`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `e9a3155b790e9ef977240d1de95124b90cec9bed978f357dbf223b5b2e1b2976`

## Current contract

`TypedJsonValueCodec` recursively normalizes the closed `SerializableValue` inventory into `JsonValue`, reconstructs typed values, and serializes strict canonical UTF-8 JSON bytes. It uses a reserved tagged envelope for tuples and forbids that metadata key in caller-owned mappings.

Canonical bytes use sorted keys, two-space indentation, finite standard JSON numbers, and one terminal newline. Decoding rejects duplicate object keys, nonstandard numeric constants, malformed or unknown typed envelopes, and unsupported values. Domain enums are intentionally excluded.

## Evidence

- `tests/projectkoios/serialization/test__TypedJsonValueCodec.py` covers recursive round trips, tuple restoration, canonical ordering, reserved metadata, duplicate keys, nonstandard numbers, and unknown tags.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/serialization/typed_values.py`
